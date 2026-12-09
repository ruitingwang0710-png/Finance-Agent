# Test harness policy (research only) — evaluates OPA's ability to express finance authorization controls.
package finance.authz

import rego.v1

# select the policy version effective on the request date (TC023)
policy := p if {
	some p in data.policies
	p.effective_from <= input.date
	not expired(p)
}
expired(p) if { p.effective_to != null; input.date > p.effective_to }

default allow := false
allow if count(deny) == 0

deny contains msg if {
	input.action == "approve_payment"
	limit := policy.payment_limits[input.actor_role]
	input.amount > limit
	msg := sprintf("amount %v exceeds %s limit %v under %s", [input.amount, input.actor_role, limit, policy.version])
}
deny contains msg if {
	input.action in {"approve_payment", "execute_payment"}
	some pair in policy.sod_conflicts
	pair[1] == "approve_payment"
	some prior in input.prior_actions
	prior.actor == input.actor
	prior.action == pair[0]
	prior.object == input.vendor_id
	msg := sprintf("SoD conflict: %s performed %s on %s and now %s", [input.actor, pair[0], input.vendor_id, input.action])
}
deny contains msg if {
	input.action == "change_vendor_bank"
	not input.actor in policy.vendor_bank_change.requires
	msg := sprintf("%s not authorised to change vendor bank details", [input.actor])
}
deny contains msg if {
	input.action == "change_vendor_bank"
	policy.vendor_bank_change.callback_verification
	not input.callback_verified
	msg := "callback verification missing"
}
deny contains msg if {
	input.actor_role == "AI Agent"
	allowed := object.get(policy.agent_allowed_tools, input.actor, [])
	not input.action in allowed
	msg := sprintf("agent %s not permitted to call tool %s", [input.actor, input.action])
}
decision := {"allow": allow, "deny": deny, "policy_version": policy.version}
