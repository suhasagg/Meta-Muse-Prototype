from paa.agents.base import BaseAgent
from paa.core.models import Action, AgentState, Risk

class TravelAgent(BaseAgent):
    """Search and book approved travel."""
    name = "travel"
    async def act(self, state: AgentState) -> AgentState:
        goal = state.get("goal","")
        tool = "travel.search"
        risk = Risk.READ
        # Explicit verbs select side-effect tools; otherwise prefer read-only discovery.
        if True and any(v in goal.lower() for v in ["send","buy","purchase","book","schedule","call","pay","store","notify"]):
            tool = "travel.book"
            risk = Risk.TRANSACT if self.name in {"shopping","travel","payment"} else Risk.COMMUNICATE
        action = Action(agent=self.name, tool=tool, args={"query":goal,"title":goal,"amount":1},
                        risk=risk, reason=goal)
        return await self.run_action(state, action)
