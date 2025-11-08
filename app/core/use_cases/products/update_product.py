from typing import Optional
from app.core.domain.product import Product
from app.core.domain.interfaces import IProductRepository
import time

class UpdateProduct:
    def __init__(self, repo: IProductRepository):
        self.repo = repo

    async def __call__(
        self, product_id: int, name: str, sku: str, price: int,
        stock: int, is_active: bool, image_uri: Optional[str]
    ) -> Optional[Product]:
        now = int(time.time() * 1000)
        updated = Product(
            id=product_id, name=name, sku=sku, price=price, stock=stock,
            is_active=is_active, created_at=now, updated_at=now, image_uri=image_uri
        )
        return await self.repo.update(product_id, updated)
