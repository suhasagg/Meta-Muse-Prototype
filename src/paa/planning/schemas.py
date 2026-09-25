from pydantic import BaseModel, Field
from typing import Literal
class PlanStep(BaseModel):
    id:str
    agent:Literal["email","browser","shopping","travel","calling","calendar","research","memory","notification","payment"]
    objective:str
    depends_on:list[str]=Field(default_factory=list)
class Plan(BaseModel):
    goal:str
    steps:list[PlanStep]
