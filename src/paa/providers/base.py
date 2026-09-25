from __future__ import annotations
from abc import ABC, abstractmethod
from paa.core.contracts import ExecutionContext
class ProviderAdapter(ABC):
    @abstractmethod
    async def invoke(self, operation:str, payload:dict, ctx:ExecutionContext)->dict: ...
