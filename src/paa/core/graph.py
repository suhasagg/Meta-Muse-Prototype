from langgraph.graph import StateGraph, START, END
from paa.core.models import AgentState
from paa.tools.gateway import ToolGateway
from paa.tools.adapters import install
from paa.agents.supervisor_agent import SupervisorAgent
from paa.agents.security_agent import SecurityAgent
from paa.agents.critic_agent import CriticAgent
from paa.agents.agentops_agent import AgentOpsAgent
from paa.agents.email_agent import EmailAgent
from paa.agents.browser_agent import BrowserAgent
from paa.agents.shopping_agent import ShoppingAgent
from paa.agents.travel_agent import TravelAgent
from paa.agents.calling_agent import CallingAgent
from paa.agents.calendar_agent import CalendarAgent
from paa.agents.research_agent import ResearchAgent
from paa.agents.memory_agent import MemoryAgent
from paa.agents.notification_agent import NotificationAgent
from paa.agents.payment_agent import PaymentAgent

gateway=ToolGateway(); install(gateway)
security=SecurityAgent(gateway); supervisor=SupervisorAgent(gateway)
critic=CriticAgent(gateway); agentops=AgentOpsAgent(gateway)
workers = {
 "email":EmailAgent(gateway),"browser":BrowserAgent(gateway),"shopping":ShoppingAgent(gateway),
 "travel":TravelAgent(gateway),"calling":CallingAgent(gateway),"calendar":CalendarAgent(gateway),
 "research":ResearchAgent(gateway),"memory":MemoryAgent(gateway),
 "notification":NotificationAgent(gateway),"payment":PaymentAgent(gateway),
}

def safe_route(s:AgentState): return "blocked" if s.get("security_flags") else "supervisor"
def worker_route(s:AgentState): return s.get("route","research")
def after_worker(s:AgentState): return "approval" if s.get("pending_action") else "critic"

async def blocked(s): return {**s,"answer":"Blocked by security policy."}
async def approval(s): return {**s,"answer":s.get("answer","Approval required.")}

def build_graph():
    g=StateGraph(AgentState)
    g.add_node("security",security.act); g.add_node("supervisor",supervisor.act)
    g.add_node("blocked",blocked); g.add_node("approval",approval)
    for n,a in workers.items(): g.add_node(n,a.act)
    g.add_node("critic",critic.act); g.add_node("agentops",agentops.act)
    g.add_edge(START,"security")
    g.add_conditional_edges("security",safe_route,{"blocked":"blocked","supervisor":"supervisor"})
    g.add_edge("blocked",END)
    g.add_conditional_edges("supervisor",worker_route,{n:n for n in workers})
    for n in workers:
        g.add_conditional_edges(n,after_worker,{"approval":"approval","critic":"critic"})
    g.add_edge("approval",END); g.add_edge("critic","agentops"); g.add_edge("agentops",END)
    return g.compile()

graph=build_graph()
