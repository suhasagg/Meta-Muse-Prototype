from paa.agents.base import BaseAgent
from paa.core.models import AgentState
class AgentOpsAgent(BaseAgent):
    name="agentops"
    async def act(self,state:AgentState)->AgentState:
        return {**state,"memory":{**state.get("memory",{}),
          "evaluation":{"actions":len(state.get("results",[])),
                        "security_flags":len(state.get("security_flags",[]))}}}
