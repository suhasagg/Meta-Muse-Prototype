from paa.agents.base import BaseAgent
from paa.core.models import AgentState
class RecoveryAgent(BaseAgent):
    name="recovery"
    async def act(self,state:AgentState)->AgentState:
        return {**state,"answer":"Execution stopped safely; retry only after resolving the failed dependency."}
