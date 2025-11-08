from pydantic import BaseModel, Field, ConfigDict
from typing import Optional

# ---------- PRODUCT ----------
class ProductCreate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    sku: str = Field(min_length=1, max_length=100)
    price: int = Field(ge=0)     # centavos
    stock: int = Field(ge=0)
    is_active: bool = True
    image_uri: Optional[str] = Field(default=None, max_length=500)

class ProductUpdate(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    sku: str = Field(min_length=1, max_length=100)
    price: int = Field(ge=0)
    stock: int = Field(ge=0)
    is_active: bool
    image_uri: Optional[str] = Field(default=None, max_length=500)

class ProductOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    name: str
    sku: str
    price: int
    stock: int
    is_active: bool
    created_at: int
    updated_at: int
    image_uri: Optional[str]
