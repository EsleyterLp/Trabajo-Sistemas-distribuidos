from fastapi import APIRouter
from app.presenter.routers import main_router, product_router

# Router principal que combina todos los módulos
ui_router = APIRouter(prefix="/ui")

# Incluir routers
ui_router.include_router(main_router.router)    # Páginas HTML
ui_router.include_router(product_router.router) # API CRUD