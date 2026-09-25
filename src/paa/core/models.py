from __future__ import annotations
from enum import Enum
from typing import Any, TypedDict
from pydantic import BaseModel, Field
from uuid import uuid4

class Risk(str, Enum):
    READ = "read"
    COMMUNICATE = "communicate"
    TRANSACT = "transact"
    PRIVILEGED = "privileged"

class Action(BaseModel):
    id: str = Field(default_factory=lambda: str(uuid4()))
    agent: str
    tool: str
    args: dict[str, Any] = Field(default_factory=dict)
    risk: Risk = Risk.READ
    reason: str = ""

class ActionResult(BaseModel):
    action_id: str
    ok: bool
    output: dict[str, Any] = Field(default_factory=dict)
    error: str | None = None

class AgentState(TypedDict, total=False):
    request_id: str
    user_id: str
    goal: str
    route: str
    plan: list[dict[str, Any]]
    pending_action: dict[str, Any] | None
    approved: bool
    results: list[dict[str, Any]]
    memory: dict[str, Any]
    security_flags: list[str]
    answer: str
