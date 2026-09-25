# System design — production reference

## Control plane
API gateway authenticates OIDC principals and produces tenant-scoped execution context. Planner produces typed plans.
LangGraph coordinates agent/subgraph transitions. Durable production deployments use a database-backed checkpointer and
a stable thread_id. Human approval uses LangGraph interrupts and resumes with Command(resume=...).

## Data plane
All external effects cross ToolGateway. Policy is deterministic. Mutation requests carry idempotency keys. Approval
tokens are signed, expire, and are bound to action+tenant. Provider credentials never enter graph state.

## Storage
PostgreSQL: workflow metadata, approvals, idempotency/outbox, durable checkpoints.
Object store: large artifacts. Vector/search system: retrievable knowledge with provenance. Redis: optional ephemeral
coordination only. Kafka: domain events and decoupled downstream processing.

## Multi-region
Home-region ownership per tenant/thread prevents concurrent workflow writers. Global API routing sends commands to the
home region. Replicated read models support low-latency reads. External mutations use idempotency + fencing. Failover
requires epoch bump/fencing to prevent split-brain workers.

## Threat model
Prompt injection; confused deputy; excessive agency; cross-tenant leakage; SSRF; secret exfiltration; malicious MCP
server; memory poisoning; approval replay; supply-chain compromise; browser escape; webhook spoofing; model-provider
outage. Controls live outside the model: authorization, egress allowlists, workload identity, signed approvals,
sandboxing, provenance, immutable audit, dependency scanning, SAST/DAST and operational kill switches.

## SLO model
Separate SLOs for API acceptance, planning, read-only actions and external mutations. Use deadline propagation,
per-provider bulkheads, circuit breakers, bounded exponential retries, DLQs and compensation workflows.
