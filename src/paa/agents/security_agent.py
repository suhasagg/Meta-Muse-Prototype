from paa.agents.base import BaseAgent
from paa.core.models import AgentState
from paa.security.guard import InjectionGuard

class SecurityAgent(BaseAgent):
    name="security"
    def __init__(self, gateway):
        super().__init__(gateway); self.guard=InjectionGuard()
    async def act(self, state: AgentState) -> AgentState:
        r=self.guard.inspect(state.get("goal",""))
        return {**state, "security_flags":r.flags,
                "answer": state.get("answer","") if r.safe else "Request blocked by input security policy."}
