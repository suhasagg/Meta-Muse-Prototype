from paa.agents.base import BaseAgent
from paa.core.models import AgentState
class CriticAgent(BaseAgent):
    name="critic"
    async def act(self,state:AgentState)->AgentState:
        failures=[r for r in state.get("results",[]) if not r.get("ok")]
        return {**state,"answer":("Completed with failures." if failures else
                state.get("answer") or f"Completed {len(state.get('results',[]))} action(s).")}
