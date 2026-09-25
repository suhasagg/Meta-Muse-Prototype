import pytest
from paa.security.approval import ApprovalSigner
from paa.memory.store import MemoryStore

def test_approval_bound_to_action_and_tenant():
    s=ApprovalSigner("secret")
    t=s.issue("a1","tenant-a")
    assert s.verify(t,"a1","tenant-a")
    assert not s.verify(t,"a2","tenant-a")
    assert not s.verify(t,"a1","tenant-b")

@pytest.mark.asyncio
async def test_memory_tenant_isolation():
    m=MemoryStore()
    await m.put("t1","u","prefs","x",{"v":1},"user")
    assert await m.get("t1","u","prefs","x")
    assert await m.get("t2","u","prefs","x") is None
