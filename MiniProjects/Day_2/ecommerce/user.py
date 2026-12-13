
from dataclasses import dataclass, field
import uuid

@dataclass
class User:
    name: str
    role: str
    id: str = field(default_factory=lambda : str(uuid.uuid4()))