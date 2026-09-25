from paa.planning.schemas import Plan, PlanStep
class StructuredPlanner:
    """Deterministic fallback planner. A bound LLM can emit the same Pydantic Plan schema."""
    KEYWORDS={"email":"email","mail":"email","buy":"shopping","shop":"shopping","flight":"travel",
      "hotel":"travel","call":"calling","meeting":"calendar","calendar":"calendar","pay":"payment",
      "notify":"notification","remember":"memory","research":"research","search":"browser"}
    async def plan(self,goal:str)->Plan:
        route="research"
        for k,v in self.KEYWORDS.items():
            if k in goal.lower(): route=v; break
        return Plan(goal=goal,steps=[PlanStep(id="step-1",agent=route,objective=goal)])
