from app.core.domain.product import Product
from .models import ProductModel

def product_to_entity(m: ProductModel) -> Product:
    return Product(
        id=m.id,
        name=m.name,
        sku=m.sku,
        price=m.price,
        stock=m.stock,
        is_active=m.is_active,
        created_at=m.created_at,
        updated_at=m.updated_at,
        image_uri=m.image_uri,
    )
