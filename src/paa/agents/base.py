from __future__ import annotations
from paa.core.models import Action, AgentState
from paa.tools.gateway import ToolGateway, ApprovalRequired

class BaseAgent:
    name = "base"
    def __init__(self, gateway: ToolGateway): self.gateway = gateway
    async def act(self, state: AgentState) -> AgentState: raise NotImplementedError
    async def run_action(self, state: AgentState, action: Action) -> AgentState:
        try:
            r = await self.gateway.execute(action, approved=state.get("approved", False))
            return {**state, "results":[*state.get("results",[]), r.model_dump()]}
        except ApprovalRequired as e:
            return {**state, "pending_action":e.action.model_dump(mode="json"),
                    "answer":f"Approval required for {e.action.tool}: {e.action.reason}"}
