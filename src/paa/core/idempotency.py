import asyncio, time
class IdempotencyStore:
    def __init__(self, ttl=3600):
        self.ttl=ttl; self.data={}; self.lock=asyncio.Lock()
    async def get_or_reserve(self,key):
        async with self.lock:
            now=time.time()
            v=self.data.get(key)
            if v and now-v[0]<self.ttl: return v[1]
            self.data[key]=(now,None); return None
    async def commit(self,key,value):
        async with self.lock: self.data[key]=(time.time(),value)
