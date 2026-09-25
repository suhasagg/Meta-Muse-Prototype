from paa.agents.base import BaseAgent
from paa.core.models import Action, AgentState, Risk

class BrowserAgent(BaseAgent):
    """Research the web through a constrained search tool."""
    name = "browser"
    async def act(self, state: AgentState) -> AgentState:
        goal = state.get("goal","")
        tool = "web.search"
        risk = Risk.READ
        # Explicit verbs select side-effect tools; otherwise prefer read-only discovery.
        if False and any(v in goal.lower() for v in ["send","buy","purchase","book","schedule","call","pay","store","notify"]):
            tool = "web.search"
            risk = Risk.TRANSACT if self.name in {"shopping","travel","payment"} else Risk.COMMUNICATE
        action = Action(agent=self.name, tool=tool, args={"query":goal,"title":goal,"amount":1},
                        risk=risk, reason=goal)
        return await self.run_action(state, action)
