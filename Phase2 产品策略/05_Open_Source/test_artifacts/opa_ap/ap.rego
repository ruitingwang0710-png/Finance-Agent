package ap
# Phase 2A R06 synthetic AP control policies (researcher-written). Candidate requirement tests only; not a product design.
import rego.v1
default allow_payment := false
default allow_tool := false

approver := data.doa[input.approval.approver_id]

deny contains "approver_not_human" if input.approval.approver_type != "human"
deny contains "self_approval" if input.approval.approver_id == input.bill.created_by
deny contains "self_approval_agent_on_behalf" if input.approval.approver_id == input.bill.initiated_for
deny contains "approver_unknown" if not approver
deny contains "over_limit" if input.bill.amount > approver.limit
deny contains "entity_out_of_scope" if not input.bill.entity in approver.entities
deny contains "approval_expired" if time.parse_rfc3339_ns(input.now) - time.parse_rfc3339_ns(input.approval.at) > data.policy.approval_validity_days * 86400000000000
deny contains "changed_after_approval" if input.approval.bill_hash != input.bill.hash
deny contains "rule_version_changed" if input.approval.policy_version != data.policy.version
deny contains "bank_details_unverified" if not data.supplier_master[input.bill.supplier_id].verified
deny contains "payee_account_mismatch" if {
	m := data.supplier_master[input.bill.supplier_id]
	[input.payment_line.bsb, input.payment_line.account] != [m.bsb, m.account]
}
allow_payment if count(deny) == 0

allow_tool if {
	some t in data.agent_tools[input.agent_id]
	t == input.tool
	input.entity in data.agent_entities[input.agent_id]
}
