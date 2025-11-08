# app/infrastructure/db.py
from typing import AsyncGenerator
from sqlalchemy.ext.asyncio import create_async_engine, AsyncSession
from sqlalchemy.orm import sessionmaker, DeclarativeBase
from app.config import settings

# Engine async usando MySQL + aiomysql
engine = create_async_engine(
    settings.database_url,
    echo=False,          # pon True si quieres ver SQL en consola
    future=True,
    pool_pre_ping=True
)

# Declarative Base (para definir modelos)
class Base(DeclarativeBase):
    pass

# Session factory
AsyncSessionLocal = sessionmaker(
    bind=engine,
    class_=AsyncSession,
    expire_on_commit=False
)

# Dependencia de FastAPI (inyección de sesiones)
async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async with AsyncSessionLocal() as session:
        yield session
