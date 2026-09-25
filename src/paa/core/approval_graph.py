from langgraph.graph import StateGraph, START, END
from langgraph.types import interrupt
from langgraph.checkpoint.memory import InMemorySaver
from paa.core.models import AgentState

def build_approval_demo():
    async def propose(s:AgentState):
        return {**s,"pending_action":{"id":"demo","tool":"external.mutation","reason":s.get("goal","")}}
    async def approve(s:AgentState):
        decision=interrupt({"kind":"approval","action":s["pending_action"]})
        return {**s,"approved":bool(decision)}
    async def execute(s:AgentState):
        return {**s,"answer":"approved and ready for policy-gated execution" if s.get("approved") else "denied"}
    g=StateGraph(AgentState); g.add_node("propose",propose); g.add_node("approve",approve); g.add_node("execute",execute)
    g.add_edge(START,"propose"); g.add_edge("propose","approve"); g.add_edge("approve","execute"); g.add_edge("execute",END)
    return g.compile(checkpointer=InMemorySaver())
