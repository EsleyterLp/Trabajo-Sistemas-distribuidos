from sqlalchemy.orm import Mapped, mapped_column
from sqlalchemy import String, Boolean, BigInteger, Integer, text, Index, UniqueConstraint
from app.infrastructure.db import Base

class ProductModel(Base):
    __tablename__ = "products"

    id: Mapped[int] = mapped_column(primary_key=True, autoincrement=True)
    name: Mapped[str] = mapped_column(String(255), nullable=False)
    sku: Mapped[str] = mapped_column(String(100), nullable=False)
    price: Mapped[int] = mapped_column(BigInteger, nullable=False)  # centavos
    stock: Mapped[int] = mapped_column(Integer, nullable=False, default=0, server_default=text("0"))
    is_active: Mapped[bool] = mapped_column(Boolean, nullable=False, default=True, server_default=text("1"))
    created_at: Mapped[int] = mapped_column(BigInteger, nullable=False)
    updated_at: Mapped[int] = mapped_column(BigInteger, nullable=False)
    image_uri: Mapped[str | None] = mapped_column(String(500), nullable=True)

    __table_args__ = (
        UniqueConstraint("sku", name="uq_products_sku"),
        Index("ix_products_name", "name"),
        Index("ix_products_sku", "sku"),
        Index("ix_products_is_active", "is_active"),
    )
