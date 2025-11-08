from fastapi import APIRouter, Depends, HTTPException, status, Query
from typing import Optional
from app.api.schemas import ProductCreate, ProductUpdate, ProductOut
from app.api.deps import get_product_repo
from app.core.domain.interfaces import IProductRepository
from app.core.use_cases.products.create_product import CreateProduct
from app.core.use_cases.products.get_product import GetProduct
from app.core.use_cases.products.list_products import ListProducts
from app.core.use_cases.products.update_product import UpdateProduct
from app.core.use_cases.products.delete_product import DeleteProduct

router = APIRouter(prefix="/products", tags=["products"])

@router.post("", response_model=ProductOut, status_code=status.HTTP_201_CREATED)
async def create_product(payload: ProductCreate, repo: IProductRepository = Depends(get_product_repo)):
    # (opcional) Validar SKU único
    existing = await repo.get_by_sku(payload.sku)
    if existing:
        raise HTTPException(status_code=409, detail="SKU ya existe")
    uc = CreateProduct(repo)
    return await uc(
        name=payload.name, sku=payload.sku, price=payload.price,
        stock=payload.stock, is_active=payload.is_active, image_uri=payload.image_uri
    )

@router.get("", response_model=list[ProductOut])
async def list_products(
    q: Optional[str] = Query(None, description="Buscar por name/sku"),
    skip: int = Query(0, ge=0), limit: int = Query(50, ge=1, le=200),
    repo: IProductRepository = Depends(get_product_repo)
):
    uc = ListProducts(repo)
    return await uc(q=q, skip=skip, limit=limit)

@router.get("/{product_id}", response_model=ProductOut)
async def get_product(product_id: int, repo: IProductRepository = Depends(get_product_repo)):
    uc = GetProduct(repo)
    prod = await uc(product_id)
    if not prod:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return prod

@router.put("/{product_id}", response_model=ProductOut)
async def update_product(product_id: int, payload: ProductUpdate, repo: IProductRepository = Depends(get_product_repo)):
    # (opcional) Validar SKU único si cambia
    existing = await repo.get_by_sku(payload.sku)
    if existing and existing.id != product_id:
        raise HTTPException(status_code=409, detail="SKU ya existe en otro producto")
    uc = UpdateProduct(repo)
    updated = await uc(
        product_id=product_id, name=payload.name, sku=payload.sku,
        price=payload.price, stock=payload.stock,
        is_active=payload.is_active, image_uri=payload.image_uri
    )
    if not updated:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return updated

@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(product_id: int, repo: IProductRepository = Depends(get_product_repo)):
    uc = DeleteProduct(repo)
    ok = await uc(product_id)
    if not ok:
        raise HTTPException(status_code=404, detail="Producto no encontrado")
    return None
