from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.infrastructure.db import get_session
from app.infrastructure.sqlalchemy.repositories import ProductRepository

async def get_product_repo(session: AsyncSession = Depends(get_session)) -> ProductRepository:
    return ProductRepository(session)
