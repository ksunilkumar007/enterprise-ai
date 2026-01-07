# agents/schemas.py
from dataclasses import dataclass, field
from typing import List
import uuid

@dataclass
class ToolDeps:
    """The security context passed to every tool call."""
    user_id: str
    scopes: List[str]
    request_id: str = field(default_factory=lambda: str(uuid.uuid4()))
