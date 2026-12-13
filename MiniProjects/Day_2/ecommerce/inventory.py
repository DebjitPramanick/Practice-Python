
from dataclasses import dataclass, field
import uuid

@dataclass
class Inventory:
    id: str = field(default_factory=lambda : str(uuid.uuid4()))