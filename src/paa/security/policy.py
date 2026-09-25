from __future__ import annotations
from dataclasses import dataclass
from paa.core.models import Action, Risk

@dataclass(frozen=True)
class Decision:
    allow: bool
    approval_required: bool
    reason: str

class PolicyEngine:
    """Deterministic authorization boundary. Model output never overrides this."""
    blocked_tools = {"shell", "raw_socket", "credential_dump"}
    approval_risks = {Risk.COMMUNICATE, Risk.TRANSACT, Risk.PRIVILEGED}

    def evaluate(self, action: Action) -> Decision:
        if action.tool in self.blocked_tools:
            return Decision(False, False, "tool is globally denied")
        if action.risk in self.approval_risks:
            return Decision(True, True, f"{action.risk.value} action requires approval")
        return Decision(True, False, "read-only action allowed")
