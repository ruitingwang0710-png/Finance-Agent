"""TC015 close failure recovery with Temporal (dev server v1.10.4, Python SDK 1.38.0). No LLM; deterministic.
Scenario: month-end close for fictional Aurora Quill, Nov-2026.
 step1 post_accrual (idempotency key) -> step2 fx_reval (fails transiently twice, then succeeds -> retry)
 step3 post_intercompany (permanent error) -> compensation: reverse step1 & step2 postings.
Checks: retries happen automatically; idempotency key prevents double-posting when an activity is re-run;
compensation leaves fake ERP net zero; workflow history is retrievable as an execution record."""
import asyncio, json, sys, uuid
from datetime import timedelta
from temporalio import activity, workflow
from temporalio.client import Client
from temporalio.worker import Worker
from temporalio.common import RetryPolicy
from temporalio.exceptions import ApplicationError, ActivityError

ERP = {"journals": {}, "attempts": {}}   # fake ERP, keyed by idempotency key

@activity.defn
async def post_journal(key: str, desc: str, amount: float) -> str:
    ERP["attempts"][key] = ERP["attempts"].get(key, 0) + 1
    if desc == "FX revaluation" and ERP["attempts"][key] <= 2:
        raise RuntimeError("ERP timeout (simulated transient)")
    if desc == "Intercompany elimination":
        raise ApplicationError("Counterparty ledger locked (simulated permanent)", non_retryable=True)
    if key in ERP["journals"]:            # idempotent: already posted
        return "duplicate-ignored"
    ERP["journals"][key] = amount
    return "posted"

@activity.defn
async def reverse_journal(key: str) -> str:
    rk = key + ":rev"
    if rk not in ERP["journals"] and key in ERP["journals"]:
        ERP["journals"][rk] = -ERP["journals"][key]
    return "reversed"

@workflow.defn
class CloseWorkflow:
    @workflow.run
    async def run(self, period: str) -> dict:
        rp = RetryPolicy(maximum_attempts=5, initial_interval=timedelta(milliseconds=200), backoff_coefficient=1.0)
        done, log = [], []
        steps = [(f"{period}:ACCR", "Accrual", 12500.0), (f"{period}:FX", "FX revaluation", -830.4),
                 (f"{period}:IC", "Intercompany elimination", 4000.0)]
        try:
            for key, desc, amt in steps:
                r = await workflow.execute_activity(post_journal, args=[key, desc, amt],
                        start_to_close_timeout=timedelta(seconds=10), retry_policy=rp)
                done.append(key); log.append(f"{key}:{r}")
            return {"status": "closed", "log": log}
        except ActivityError as e:
            log.append(f"failure:{e.cause}")
            for key in reversed(done):
                await workflow.execute_activity(reverse_journal, key, start_to_close_timeout=timedelta(seconds=10))
                log.append(f"{key}:compensated")
            return {"status": "failed-compensated", "log": log}

async def main():
    c = await Client.connect("localhost:7233")
    tq = "tc015-" + uuid.uuid4().hex[:6]
    async with Worker(c, task_queue=tq, workflows=[CloseWorkflow], activities=[post_journal, reverse_journal]):
        wid = "close-2026-11-" + uuid.uuid4().hex[:6]
        res = await c.execute_workflow(CloseWorkflow.run, "2026-11", id=wid, task_queue=tq)
        # Idempotency probe: re-run the accrual activity directly as a second workflow-free call
        again = await post_journal("2026-11:ACCR", "Accrual", 12500.0)
        h = await c.get_workflow_handle(wid).fetch_history()
        ev_types = [e.event_type for e in h.events]
    net = round(sum(ERP["journals"].values()), 2)
    out = {"workflow_result": res, "erp_journals": ERP["journals"], "attempts": ERP["attempts"],
           "net_after_compensation": net, "idempotent_rerun": again, "history_events": len(ev_types),
           "activity_task_failed_events_in_history": sum(1 for t in ev_types if t == 13)}
    print(json.dumps(out, indent=1))
    ok = res["status"] == "failed-compensated" and net == 0 and ERP["attempts"]["2026-11:FX"] == 3 and again == "duplicate-ignored"
    print("RESULT: retry+compensation+idempotency as designed =", ok)
if __name__ == "__main__":
    asyncio.run(main())
