
from dataclasses import dataclass, field
import uuid

@dataclass
class Product:
    code: str
    name: str
    price: int
    stock: int
    inventory_id: str
    id: str = field(default_factory=lambda : str(uuid.uuid4()))