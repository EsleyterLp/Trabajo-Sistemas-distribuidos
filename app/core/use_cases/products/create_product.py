from typing import Optional
from app.core.domain.product import Product
from app.core.domain.interfaces import IProductRepository
import time

class CreateProduct:
    def __init__(self, repo: IProductRepository):
        self.repo = repo

    async def __call__(
        self, name: str, sku: str, price: int, stock: int,
        is_active: bool = True, image_uri: Optional[str] = None
    ) -> Product:
        now = int(time.time() * 1000)
        p = Product(
            id=None, name=name, sku=sku, price=price, stock=stock,
            is_active=is_active, created_at=now, updated_at=now, image_uri=image_uri
        )
        return await self.repo.create(p)
