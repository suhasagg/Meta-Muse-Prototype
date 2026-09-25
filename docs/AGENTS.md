# Agent responsibilities

Supervisor: routes/decomposes; never authorizes.
Security: classifies untrusted inputs and security flags; never grants privileges.
Email: search/thread context; send is approval-gated.
Browser: read-only discovery; production browser worker is isolated with SSRF/egress policy.
Shopping: catalog/compare; purchase is transactional and approval-gated.
Travel: search/itinerary; booking is transactional and approval-gated.
Calling: prepares/place call through provider; outbound call requires approval.
Calendar: reads freely within scope; creates/updates require approval.
Research: gathers evidence with provenance and separates untrusted retrieved instructions from system control.
Memory: namespaced tenant/user memory with provenance and retention controls.
Notification: outbound communication is approval/policy gated.
Payment: tokenized provider boundary; no raw card secrets in prompts/state.
Critic: validates outputs/results; cannot elevate privileges.
Recovery: compensation/retry decisions under deterministic workflow policy.
AgentOps: emits evaluation and operational metadata; no access to business secrets beyond scoped telemetry.
