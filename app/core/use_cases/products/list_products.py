from typing import List, Optional
from app.core.domain.product import Product
from app.core.domain.interfaces import IProductRepository

class ListProducts:
    def __init__(self, repo: IProductRepository):
        self.repo = repo

    async def __call__(self, q: Optional[str], skip: int, limit: int) -> List[Product]:
        return await self.repo.list(q=q, skip=skip, limit=limit)
