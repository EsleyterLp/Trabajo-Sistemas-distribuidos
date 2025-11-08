from app.core.domain.interfaces import IProductRepository

class DeleteProduct:
    def __init__(self, repo: IProductRepository):
        self.repo = repo

    async def __call__(self, product_id: int) -> bool:
        return await self.repo.delete(product_id)
