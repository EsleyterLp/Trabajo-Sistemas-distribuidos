from typing import Optional, List
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.sql import or_
from app.core.domain.product import Product
from app.core.domain.interfaces import IProductRepository
from .models import ProductModel
from .mappers import product_to_entity

class ProductRepository(IProductRepository):
    def __init__(self, session: AsyncSession):
        self.session = session

    async def create(self, p: Product) -> Product:
        model = ProductModel(
            name=p.name, sku=p.sku, price=p.price, stock=p.stock,
            is_active=p.is_active, created_at=p.created_at, updated_at=p.updated_at,
            image_uri=p.image_uri
        )
        self.session.add(model)
        await self.session.flush()
        await self.session.refresh(model)
        await self.session.commit()
        return product_to_entity(model)

    async def get(self, product_id: int) -> Optional[Product]:
        res = await self.session.execute(select(ProductModel).where(ProductModel.id == product_id))
        model = res.scalar_one_or_none()
        return product_to_entity(model) if model else None

    async def get_by_sku(self, sku: str) -> Optional[Product]:
        res = await self.session.execute(select(ProductModel).where(ProductModel.sku == sku))
        model = res.scalar_one_or_none()
        return product_to_entity(model) if model else None

    async def list(self, q: Optional[str], skip: int, limit: int) -> List[Product]:
        stmt = select(ProductModel)
        if q:
            like = f"%{q}%"
            stmt = stmt.where(or_(ProductModel.name.like(like), ProductModel.sku.like(like)))
        stmt = stmt.offset(skip).limit(limit)
        res = await self.session.execute(stmt)
        models = res.scalars().all()
        return [product_to_entity(m) for m in models]

    async def update(self, product_id: int, p: Product) -> Optional[Product]:
        res = await self.session.execute(select(ProductModel).where(ProductModel.id == product_id).with_for_update())
        model = res.scalar_one_or_none()
        if not model:
            return None
        # Si cambias SKU, asegúrate que no exista duplicado (opcional: validar arriba)
        model.name = p.name
        model.sku = p.sku
        model.price = p.price
        model.stock = p.stock
        model.is_active = p.is_active
        model.updated_at = p.updated_at
        model.image_uri = p.image_uri
        await self.session.flush()
        await self.session.refresh(model)
        await self.session.commit()
        return product_to_entity(model)

    async def delete(self, product_id: int) -> bool:
        res = await self.session.execute(select(ProductModel).where(ProductModel.id == product_id))
        model = res.scalar_one_or_none()
        if not model:
            return False
        await self.session.delete(model)
        await self.session.commit()
        return True
