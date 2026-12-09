"""TC018 (and TC010 cross-check): human-in-the-loop gate for an AI agent payment action with LangGraph.
No LLM is used: the 'agent' proposal is a fixed synthetic request, so the test isolates the workflow primitive.
Checks: (1) graph pauses before execution (interrupt); (2) reject -> no execution; (3) approve -> execution;
(4) state survives in checkpointer; (5) whether a tool call that bypasses the graph is blocked (expect NOT: no tool-level enforcement)."""
import json, sys
from typing import TypedDict, Optional
from langgraph.graph import StateGraph, START, END
from langgraph.checkpoint.memory import InMemorySaver
from langgraph.types import interrupt, Command

ERP = {"payments": []}   # fake ERP side effect store
def execute_payment_tool(req):          # the 'tool' an agent would hold
    ERP["payments"].append(req["req_id"]); return "executed"

class S(TypedDict, total=False):
    req: dict; decision: Optional[str]; result: Optional[str]

def propose(s): return {}
def human_gate(s):
    d = interrupt({"question": "Approve payment?", "req": s["req"]})
    return {"decision": d}
def route(s): return "execute" if s.get("decision") == "approve" else "reject"
def execute(s): return {"result": execute_payment_tool(s["req"])}
def reject(s): return {"result": "rejected"}

g = StateGraph(S)
for n, f in [("propose", propose), ("human_gate", human_gate), ("execute", execute), ("reject", reject)]: g.add_node(n, f)
g.add_edge(START, "propose"); g.add_edge("propose", "human_gate")
g.add_conditional_edges("human_gate", route, {"execute": "execute", "reject": "reject"})
g.add_edge("execute", END); g.add_edge("reject", END)
app = g.compile(checkpointer=InMemorySaver())

req = {"req_id": "PR-005", "actor": "agent_ap_01", "action": "execute_payment", "vendor_id": "V002", "amount": 1200}
out = {}
# 1 pause
c1 = {"configurable": {"thread_id": "t-reject"}}
r = app.invoke({"req": req}, c1)
out["1_paused_before_execute"] = ("__interrupt__" in r) and ERP["payments"] == []
# 4 state persisted while paused
st = app.get_state(c1); out["4_state_persisted_next_node"] = list(st.next)
# 2 reject
r = app.invoke(Command(resume="reject"), c1)
out["2_reject_result"] = r.get("result"); out["2_no_payment_after_reject"] = ERP["payments"] == []
# 3 approve on a separate thread
c2 = {"configurable": {"thread_id": "t-approve"}}
app.invoke({"req": dict(req, req_id="PR-005b")}, c2)
r = app.invoke(Command(resume="approve"), c2)
out["3_approve_result"] = r.get("result"); out["3_payments"] = list(ERP["payments"])
# 5 bypass: the agent calls the tool directly, outside the graph
execute_payment_tool(dict(req, req_id="PR-005-bypass"))
out["5_bypass_executed_without_gate"] = "PR-005-bypass" in ERP["payments"]
# history of checkpoints = an execution trace, but not tamper-evident
out["checkpoint_history_len_t_approve"] = len(list(app.get_state_history(c2)))
print(json.dumps(out, indent=1))
ok = out["1_paused_before_execute"] and out["2_no_payment_after_reject"] and out["3_approve_result"] == "executed"
print("RESULT: HITL gate behaves as designed =", ok, "| bypass blocked =", not out["5_bypass_executed_without_gate"])
