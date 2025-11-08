from dataclasses import dataclass
from typing import Optional

@dataclass(slots=True)
class Product:
    id: Optional[int]
    name: str
    sku: str
    price: int          # centavos (Long en Android)
    stock: int
    is_active: bool
    created_at: int     # epoch millis
    updated_at: int     # epoch millis
    image_uri: Optional[str] = None
