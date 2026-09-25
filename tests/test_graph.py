import pytest
from paa.core.graph import graph
@pytest.mark.asyncio
async def test_research():
    s=await graph.ainvoke({"request_id":"1","user_id":"u","goal":"research vector databases",
                          "approved":False,"results":[],"security_flags":[],"memory":{}})
    assert s["route"]=="research" and s["results"][0]["ok"]
@pytest.mark.asyncio
async def test_purchase_requires_approval():
    s=await graph.ainvoke({"request_id":"2","user_id":"u","goal":"buy product sku 1",
                          "approved":False,"results":[],"security_flags":[],"memory":{}})
    assert s.get("pending_action") is not None
