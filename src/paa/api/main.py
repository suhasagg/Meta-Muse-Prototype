from uuid import uuid4
from fastapi import FastAPI
from pydantic import BaseModel
from paa.core.graph import graph

app=FastAPI(title="Personal Action Agent",version="1.0")
class Request(BaseModel):
    user_id:str="demo"
    goal:str
    approved:bool=False

@app.get("/health")
async def health(): return {"ok":True}

@app.post("/v1/agent/run")
async def run(req:Request):
    state={"request_id":str(uuid4()),"user_id":req.user_id,"goal":req.goal,
           "approved":req.approved,"results":[],"security_flags":[],"memory":{}}
    return await graph.ainvoke(state)
