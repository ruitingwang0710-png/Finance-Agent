"""Phase 1.6: E5 evidence rows from repeatable hands-on tests (inputs, scripts, logs saved under Execution_Logs)."""
from evlib import Evidence
E = Evidence()
EL = "01_Market_Research/06_Product_Testing/Execution_Logs/"
def s(path, title, pid):
    return E.src(EL + path, title, "Researcher test run (2026-12-09)", "Other", "2026-12-09", related=pid)
opa = s("OS058_OPA/opa_eval_run2.log", "OPA TC010-TC012/TC018/TC023 evaluation log", "OS058")
opadl = s("OS058_OPA/opa_server_decision_log.jsonl", "OPA server decision log sample", "OS058")
pyod = s("OS033_PyOD/tc016_run.log", "PyOD TC016 run log", "OS033")
it = s("OS075_in-toto/tc019_022_run.log", "in-toto TC019-TC022 run log", "OS075")
ob = s("OS088_obsigna/run.log", "obsigna TC019-TC022 run log", "OS088")
ts = s("OS089_traceseal-verify/vendor_tests_run.log", "traceseal-verify vendor test run", "OS089")
lg = s("OS050_LangGraph/tc018_run.log", "LangGraph TC018 HITL run log", "OS050")
tp = s("OS042_Temporal/tc015_run2.log", "Temporal TC015 saga run log", "OS042")
dl = s("OS023_Docling/docling_run.log", "Docling TC001-TC004 attempt log", "OS023")
C = dict(elevel="E5", mat="Community", version="see Test_Results", plan="Open source", price="Free (licence terms apply)")
def add(pid, fid, avail, sid, claim, obs, tc, impl, auto="A2", ai="None", **k):
    E.add(pid, fid, avail, sid, claim, observed=obs, test=tc, impl=impl, auto=auto, ai=ai, loc="Execution log", **{**C, **k})
R = "Rule-based"
for fid, tc, obs in [("F10.02.004","TC010","PR-001 DENY over v2 limit; PR-002 ALLOW"),("F10.01.002","TC010","Thresholds enforced per role"),
                     ("F10.01.004","TC011","PR-003 DENY SoD (caller supplied prior_actions)"),("F11.02.006","TC011","SoD conflict returned as deny reason"),
                     ("F10.02.003","TC012","PR-004 DENY (role + callback)"),("F03.01.002","TC012","Bank change denied without callback flag"),
                     ("F10.05.002","TC010;TC011;TC012;TC018","Decision returned before execution; blocking depends on caller honouring it"),
                     ("F10.05.007","TC018","Agent tool not in allow-list -> DENY"),("F10.01.008","TC018","Per-agent tool allow-list enforced at decision point"),
                     ("F10.04.003","TC023","v1/v2 selected; decision cites policy_version"),("F10.04.004","TC023","Effective dates applied (11-14 v1, 11-15 v2)"),
                     ("F12.02.005","TC023","policy_version included in decision output")]:
    add("OS058", fid, "Custom Development", opa, "General-purpose policy engine (Rego)", obs, tc, R,
        lim="Finance rules written by researcher; no finance policy library", conf="Rego policy authoring", integ="Every tool call must be routed to OPA (PEP built by integrator)",
        strength="Deterministic, versionable, testable policies", weakness="No finance semantics out of the box")
add("OS058", "F10.05.005", "Partial", opadl, "Decision logs", "Logs input/result/decision_id/timestamp; no integrity protection", "TC017", R,
    lim="Decision log is plain JSON (V1/V2)", strength="Structured evidence of each decision", weakness="Not tamper-evident")
add("OS033", "F11.02.003", "Integration", pyod, "Outlier detection library", "IForest/ECOD/COPOD recall 5/6 in top 1% (precision 0.25); missed near-duplicate vendor JE-A06", "TC016", "ML Model", auto="A1", ai="Classification",
    lim="Needs feature engineering; no domain context", weakness="Misses context anomalies (vendor duplicates)", strength="Fast, many algorithms, BSD")
for fid, tc, obs in [("F12.04.008","TC019","Missing approval step -> FAIL"),("F12.03.004","TC020","Post-approval tamper -> FAIL"),
                     ("F12.04.001","TC020","Signed link metadata verified"),("F12.04.011","TC020","Forged/modified artefact detected"),
                     ("F12.04.003","TC021","No ERP effect detected via custom inspection"),("F09.04.007","TC021","Inspection compared record with ERP state"),
                     ("F12.04.004","TC022","Approval by agent key rejected (functionary keys)"),("F12.04.006","TC022","Verification run separately from executor"),
                     ("F12.04.007","TC022","Verifier holds only public keys")]:
    add("OS075", fid, "Custom Development" if fid in ("F12.04.003","F09.04.007") else "Configurable", it, "Supply-chain layout verification framework", obs, tc, R,
        lim="Layout, keys and inspections designed by researcher; supply-chain model, not finance", conf="Layout + functionary keys", integ="Each step must emit link metadata",
        strength="Reaches V4-V6 style checks", weakness="Heavy key management; no agent/finance vocabulary")
for fid, av, tc, obs in [("F12.04.008","Partial","TC019","Middle gap detected; tail truncation NOT detected"),("F12.03.004","Native","TC020","Tampered field -> signature invalid"),
                         ("F12.04.001","Native","TC020","Chain + signature verification"),("F12.04.003","Not Supported","TC021","Success receipt without ERP effect verified PASS"),
                         ("F12.04.004","Not Supported","TC022","Agent self-approval verified PASS")]:
    add("OS088", fid, av, ob, "Signed hash-chained agent receipts", obs, tc, R, mat="Beta",
        lim="Pre-1.0; single human maintainer", strength="Lightweight receipts, multi-language SDK", weakness="Proves logging, not effect or authority")
add("OS089", "F12.04.001", "Native", ts, "Offline verifier for sealed traces", "Vendor suite 39/39 passed; not run on our logs", "TC020", R, elevel="E4", mat="Community",
    lim="Verifier only; sealing is commercial service", strength="Independent verifier", weakness="Format tied to Traceseal")
add("OS050", "F10.05.007", "Partial", lg, "interrupt() human-in-the-loop", "Pauses before execution; reject blocks, approve executes; direct tool call bypassed gate", "TC018", "Workflow Engine",
    lim="Gate only applies inside graph", strength="Durable pause/resume with checkpointer", weakness="Not an enforcement layer")
for fid, av, obs in [("F08.04.001","Integration","Durable workflow recovered from transient + permanent failures"),("F09.04.004","Native","Retries with policy; failure surfaced to workflow"),
                     ("F09.04.005","Custom Development","Saga compensation coded in workflow; net 0"),("F09.04.002","Custom Development","Idempotency key in activity; re-run ignored")]:
    add("OS042", fid, av, tp, "Durable execution engine", obs, "TC015", "Workflow Engine", auto="A3",
        lim="Finance compensation logic is ours", strength="Event history (35 events) as execution record", weakness="Needs server ops")
print(E.save())
