from __future__ import annotations
from typing import Any, Awaitable, Callable
from paa.core.models import Action, ActionResult
from paa.security.policy import PolicyEngine
from paa.security.audit import AuditLog

Handler = Callable[[dict[str, Any]], Awaitable[dict[str, Any]]]

class ApprovalRequired(Exception):
    def __init__(self, action: Action):
        self.action = action
        super().__init__(f"approval required: {action.id}")

class ToolGateway:
    """Single choke point for tools: authorization, approvals, audit, execution."""
    def __init__(self, policy: PolicyEngine | None = None):
        self.policy = policy or PolicyEngine()
        self.audit = AuditLog()
        self.handlers: dict[str, Handler] = {}

    def register(self, name: str, handler: Handler):
        self.handlers[name] = handler

    async def execute(self, action: Action, approved: bool = False) -> ActionResult:
        decision = self.policy.evaluate(action)
        self.audit.append({"type":"policy", "action":action.model_dump(mode="json"),
                           "decision":decision.__dict__})
        if not decision.allow:
            return ActionResult(action_id=action.id, ok=False, error=decision.reason)
        if decision.approval_required and not approved:
            raise ApprovalRequired(action)
        handler = self.handlers.get(action.tool)
        if not handler:
            return ActionResult(action_id=action.id, ok=False, error="unknown tool")
        try:
            out = await handler(action.args)
            result = ActionResult(action_id=action.id, ok=True, output=out)
        except Exception as e:
            result = ActionResult(action_id=action.id, ok=False, error=type(e).__name__)
        self.audit.append({"type":"tool_result","result":result.model_dump(mode="json")})
        return result
