from paa.agents.base import BaseAgent
from paa.core.models import Action, AgentState, Risk

class MemoryAgent(BaseAgent):
    """Read/write scoped user memory."""
    name = "memory"
    async def act(self, state: AgentState) -> AgentState:
        goal = state.get("goal","")
        tool = "memory.get"
        risk = Risk.READ
        # Explicit verbs select side-effect tools; otherwise prefer read-only discovery.
        if True and any(v in goal.lower() for v in ["send","buy","purchase","book","schedule","call","pay","store","notify"]):
            tool = "memory.put"
            risk = Risk.TRANSACT if self.name in {"shopping","travel","payment"} else Risk.COMMUNICATE
        action = Action(agent=self.name, tool=tool, args={"query":goal,"title":goal,"amount":1},
                        risk=risk, reason=goal)
        return await self.run_action(state, action)
