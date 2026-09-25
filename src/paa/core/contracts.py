from __future__ import annotations
from typing import Any, Protocol
from pydantic import BaseModel, Field
from uuid import uuid4
from datetime import datetime, timezone

class Principal(BaseModel):
    tenant_id: str
    user_id: str
    roles: set[str] = Field(default_factory=set)

class ExecutionContext(BaseModel):
    request_id: str = Field(default_factory=lambda: str(uuid4()))
    thread_id: str = Field(default_factory=lambda: str(uuid4()))
    principal: Principal
    deadline_ms: int = 30000
    idempotency_key: str = Field(default_factory=lambda: str(uuid4()))
    created_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))

class Evidence(BaseModel):
    source: str
    content: str
    trust: str = "untrusted"
    metadata: dict[str, Any] = Field(default_factory=dict)

class AgentOutcome(BaseModel):
    agent: str
    summary: str
    evidence: list[Evidence] = Field(default_factory=list)
    artifacts: dict[str, Any] = Field(default_factory=dict)

class Provider(Protocol):
    async def invoke(self, operation: str, payload: dict[str, Any], ctx: ExecutionContext) -> dict[str, Any]: ...
