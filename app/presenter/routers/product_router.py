from typing import Optional, List
from fastapi import APIRouter, Depends, Query, Path, status, HTTPException
from pydantic import BaseModel, Field

from app.api.deps import get_product_repo
from app.core.domain.interfaces import IProductRepository
from app.core.use_cases.products.create_product import CreateProduct
from app.core.use_cases.products.get_product import GetProduct
from app.core.use_cases.products.list_products import ListProducts
from app.core.use_cases.products.update_product import UpdateProduct
from app.core.use_cases.products.delete_product import DeleteProduct

# Router solo para API (sin páginas HTML)
router = APIRouter(prefix="/product", tags=["ui-products-api"])

# ---------- Modelos Pydantic ----------
class ProductCreateUI(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    sku: str = Field(min_length=1, max_length=100)
    price: int = Field(ge=0, description="Precio en centavos")
    stock: int = Field(ge=0)
    is_active: bool = True
    image_uri: Optional[str] = Field(default=None, max_length=500)

class ProductUpdateUI(BaseModel):
    name: str = Field(min_length=1, max_length=255)
    sku: str = Field(min_length=1, max_length=100)
    price: int = Field(ge=0)
    stock: int = Field(ge=0)
    is_active: bool
    image_uri: Optional[str] = Field(default=None, max_length=500)

class ProductOutUI(BaseModel):
    id: int
    name: str
    sku: str
    price: int
    stock: int
    is_active: bool
    image_uri: Optional[str]
    created_at: Optional[int] = None
    updated_at: Optional[int] = None

# ---------- API Endpoints ----------
@router.get("/", response_model=List[ProductOutUI])
async def list_products(
    q: Optional[str] = Query(None, description="Buscar por name/sku"),
    skip: int = Query(0, ge=0),
    limit: int = Query(50, ge=1, le=200),
    repo: IProductRepository = Depends(get_product_repo),
):
    """Listar productos con búsqueda opcional"""
    items = await ListProducts(repo)(q=q, skip=skip, limit=limit)
    return [
        ProductOutUI(
            id=p.id,
            name=p.name,
            sku=p.sku,
            price=p.price,
            stock=p.stock,
            is_active=p.is_active,
            image_uri=p.image_uri,
            created_at=getattr(p, "created_at", None),
            updated_at=getattr(p, "updated_at", None),
        )
        for p in items
    ]

@router.post("/", response_model=ProductOutUI, status_code=status.HTTP_201_CREATED)
async def create_product(
    payload: ProductCreateUI,
    repo: IProductRepository = Depends(get_product_repo),
):
    """Crear nuevo producto"""
    try:
        created = await CreateProduct(repo)(
            name=payload.name,
            sku=payload.sku,
            price=payload.price,
            stock=payload.stock,
            is_active=payload.is_active,
            image_uri=payload.image_uri,
        )
        return ProductOutUI(
            id=created.id,
            name=created.name,
            sku=created.sku,
            price=created.price,
            stock=created.stock,
            is_active=created.is_active,
            image_uri=created.image_uri,
            created_at=getattr(created, "created_at", None),
            updated_at=getattr(created, "updated_at", None),
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.get("/{product_id}", response_model=ProductOutUI)
async def get_product(
    product_id: int = Path(..., ge=1),
    repo: IProductRepository = Depends(get_product_repo),
):
    """Obtener producto por ID"""
    p = await GetProduct(repo)(product_id)
    if not p:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return ProductOutUI(
        id=p.id,
        name=p.name,
        sku=p.sku,
        price=p.price,
        stock=p.stock,
        is_active=p.is_active,
        image_uri=p.image_uri,
        created_at=getattr(p, "created_at", None),
        updated_at=getattr(p, "updated_at", None),
    )

@router.put("/{product_id}", response_model=ProductOutUI)
async def update_product(
    payload: ProductUpdateUI,
    product_id: int = Path(..., ge=1),
    repo: IProductRepository = Depends(get_product_repo),
):
    """Actualizar producto existente"""
    current = await GetProduct(repo)(product_id)
    if not current:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    try:
        updated = await UpdateProduct(repo)(
            product_id=product_id,
            name=payload.name,
            sku=payload.sku,
            price=payload.price,
            stock=payload.stock,
            is_active=payload.is_active,
            image_uri=payload.image_uri,
        )
        if not updated:
            raise HTTPException(status_code=404, detail="No se pudo actualizar")
        return ProductOutUI(
            id=updated.id,
            name=updated.name,
            sku=updated.sku,
            price=updated.price,
            stock=updated.stock,
            is_active=updated.is_active,
            image_uri=updated.image_uri,
            created_at=getattr(updated, "created_at", None),
            updated_at=getattr(updated, "updated_at", None),
        )
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.patch("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def toggle_active(
    product_id: int = Path(..., ge=1),
    is_active: bool = Query(..., description="Activar/Desactivar producto"),
    repo: IProductRepository = Depends(get_product_repo),
):
    """Cambiar estado activo/inactivo del producto"""
    current = await GetProduct(repo)(product_id)
    if not current:
        raise HTTPException(status_code=404, detail="Producto no encontrado")

    try:
        updated = await UpdateProduct(repo)(
            product_id=product_id,
            name=current.name,
            sku=current.sku,
            price=current.price,
            stock=current.stock,
            is_active=is_active,
            image_uri=current.image_uri,
        )
        if not updated:
            raise HTTPException(status_code=404, detail="No se pudo actualizar")
    except Exception as e:
        raise HTTPException(status_code=400, detail=str(e))

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int = Path(..., ge=1),
    repo: IProductRepository = Depends(get_product_repo),
):
    """Eliminar producto"""
    ok = await DeleteProduct(repo)(product_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Producto no encontrado")