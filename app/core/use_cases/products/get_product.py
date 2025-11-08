from typing import Optional
from app.core.domain.product import Product
from app.core.domain.interfaces import IProductRepository

class GetProduct:
    def __init__(self, repo: IProductRepository):
        self.repo = repo

    async def __call__(self, product_id: int) -> Optional[Product]:
        return await self.repo.get(product_id)
