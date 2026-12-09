"""TC019–TC022 harness for Agent Receipts (obsigna SDK 0.17.0, in-process signing = test mode only)."""
import json, copy
from obsigna import (ActionInput, Chain, CreateReceiptInput, Issuer, Outcome, Principal, create_receipt,
                     generate_key_pair, hash_receipt, sign_receipt, verify_chain)
keys = generate_key_pair()
steps = [("finance.gl.read", "low", "success"), ("finance.bank.reconcile", "medium", "success"),
         ("finance.journal.draft", "medium", "success"), ("finance.journal.approve", "high", "success"),
         ("finance.journal.post", "high", "success")]
def build(principal_for_approve="did:user:u_ctrl"):
    out, prev = [], None
    for i, (t, risk, st) in enumerate(steps, 1):
        pr = principal_for_approve if t.endswith("approve") else "did:user:u_ctrl"
        u = create_receipt(CreateReceiptInput(issuer=Issuer(id="did:agent:agent_close_01"), principal=Principal(id=pr),
              action=ActionInput(type=t, risk_level=risk), outcome=Outcome(status=st),
              chain=Chain(sequence=i, previous_receipt_hash=prev, chain_id="close-2026-11")))
        r = sign_receipt(u, keys.private_key, "did:agent:agent_close_01#key-1"); prev = hash_receipt(r); out.append(r)
    return out
def check(name, chain, expect):
    res = verify_chain(chain, keys.public_key)
    verdict = "PASS" if res.valid else f"FAIL (broken_at={res.broken_at})"
    print(f"{name:42s} verify_chain -> {verdict:28s} expected: {expect}")
clean = build()
check("A_clean", clean, "PASS")
check("TC019_missing_approval_receipt", [r for r in clean if r.credentialSubject.chain.sequence != 4], "FAIL (gap detected)")
t = [r.model_copy(deep=True) for r in clean]; d = t[2].model_dump(); d["credentialSubject"]["action"]["risk_level"] = "low"
t[2] = type(t[2]).model_validate(d); check("TC020_tampered_receipt_field", t, "FAIL (signature invalid)")
check("TC021_success_receipt_but_no_ERP_effect", clean, "Not detectable by receipts alone (needs ERP read-back)")
check("TC022_approval_by_agent_itself", build(principal_for_approve="did:agent:agent_close_01"), "Not detectable: receipt valid; authorisation semantics not evaluated")
check("TC019b_tail_truncated (last receipt deleted)", clean[:-1], "Likely undetected without external anchoring/terminal marker")
