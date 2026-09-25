import asyncio
from tenacity import retry, stop_after_attempt, wait_exponential_jitter, retry_if_exception_type
class TransientProviderError(Exception): pass
class ResilientInvoker:
    def __init__(self, timeout=10): self.timeout=timeout
    @retry(stop=stop_after_attempt(3),wait=wait_exponential_jitter(initial=0.2,max=3),
           retry=retry_if_exception_type(TransientProviderError),reraise=True)
    async def call(self, provider, operation, payload, ctx):
        async with asyncio.timeout(self.timeout):
            return await provider.invoke(operation,payload,ctx)
