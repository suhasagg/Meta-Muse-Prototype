from dataclasses import dataclass
from datetime import datetime, timezone
@dataclass
class MemoryRecord:
    tenant_id:str; user_id:str; namespace:str; key:str; value:dict; provenance:str
    created_at:str
class MemoryStore:
    """Tenant/user namespaced interface. In-memory implementation for tests; Postgres adapter plugs here."""
    def __init__(self): self._d={}
    async def put(self,tenant,user,ns,key,value,provenance):
        if not provenance: raise ValueError("memory provenance required")
        r=MemoryRecord(tenant,user,ns,key,value,provenance,datetime.now(timezone.utc).isoformat())
        self._d[(tenant,user,ns,key)]=r; return r
    async def get(self,tenant,user,ns,key): return self._d.get((tenant,user,ns,key))
