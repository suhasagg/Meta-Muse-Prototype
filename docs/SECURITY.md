# Security architecture

The LLM/agent graph is not an authorization boundary.

1. All tool calls pass through `ToolGateway`.
2. `PolicyEngine` makes deterministic allow/deny/approval decisions.
3. Communicating, transactional and privileged operations require approval.
4. Credentials belong in provider adapters / Vault or KMS, never model context.
5. External content is untrusted and is screened for common injection indicators.
6. The local audit log is hash chained. Production should ship signed events to immutable storage/SIEM.
7. Containers run non-root, read-only, with Linux capabilities dropped.
8. Payment integrations should use provider tokens; never place PAN/CVV in prompts or state.
9. Browser execution should be a separate sandbox/microVM with egress allowlists and SSRF controls.
10. Memory writes require provenance, namespace isolation, retention limits, and poisoning checks.

## Production hardening
Use OIDC/OAuth2 workload identity, KMS/Vault, OPA/Cedar, mTLS/service mesh, egress proxy,
Temporal for durable long-running workflows, Kafka for events, Postgres for transactional state,
Redis for ephemeral coordination, object storage for artifacts, and OTLP Collector for telemetry.
