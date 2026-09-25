import httpx
from tenacity import retry, stop_after_attempt, wait_exponential_jitter, retry_if_exception_type
class RetryableHTTP(Exception): pass
class HTTP:
    def __init__(self, timeout=15):
        self.client=httpx.AsyncClient(timeout=httpx.Timeout(timeout),follow_redirects=False)
    @retry(stop=stop_after_attempt(4),wait=wait_exponential_jitter(initial=.25,max=5),
           retry=retry_if_exception_type(RetryableHTTP),reraise=True)
    async def request(self,method,url,**kw):
        r=await self.client.request(method,url,**kw)
        if r.status_code in (429,500,502,503,504): raise RetryableHTTP(f"upstream {r.status_code}")
        r.raise_for_status(); return r
