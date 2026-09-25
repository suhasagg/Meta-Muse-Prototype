from paa.agents.base import BaseAgent
from paa.core.models import AgentState

class SupervisorAgent(BaseAgent):
    name="supervisor"
    ROUTES = {
      "email":["email","mail","inbox"], "shopping":["shop","buy","purchase","product"],
      "travel":["travel","flight","hotel","trip","book"], "calling":["call","phone"],
      "calendar":["calendar","meeting","schedule"], "payment":["pay","payment"],
      "notification":["notify","notification"], "memory":["remember","memory","store"],
      "research":["research","find","investigate"], "browser":["web","browse","search"],
    }
    async def act(self,state:AgentState)->AgentState:
        text=state.get("goal","").lower()
        route="research"
        for candidate, words in self.ROUTES.items():
            if any(w in text for w in words):
                route=candidate; break
        return {**state,"route":route}
