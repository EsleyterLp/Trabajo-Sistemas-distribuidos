from fastapi import FastAPI
from contextlib import asynccontextmanager
from fastapi.middleware.cors import CORSMiddleware
from app.infrastructure.db import engine, Base
from app.api.routers import products as products_router
from app.presenter import ui_router

ALLOWED_ORIGINS = [
    "http://localhost:5173",
    "http://127.0.0.1:5173",
]

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Startup
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)

    # DEBUG: Ver todas las rutas
    print("\n=== TODAS LAS RUTAS ===")
    for i, route in enumerate(app.routes):
        if hasattr(route, 'methods') and hasattr(route, 'path'):
            print(f"{i}: {route.methods} {route.path}")
    print("======================\n")

    yield
    # Shutdown (si necesitas algo aquí)

app = FastAPI(title="Ventas API", version="1.0.0", lifespan=lifespan)

# CORS para el front
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,   # en dev podrías usar ["*"]
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Header Referrer-Policy (strict-origin-when-cross-origin)
@app.middleware("http")
async def add_security_headers(request, call_next):
    response = await call_next(request)
    # Política de referencia:
    # - En mismo origen: envía ruta completa
    # - A otros orígenes: envía sólo el origin
    # - En HTTPS->HTTP: no envía referrer
    response.headers["Referrer-Policy"] = "strict-origin-when-cross-origin"
    return response

# API routes
app.include_router(products_router.router, prefix="/api/v1")

# UI routes
app.include_router(ui_router)

@app.get("/")
def root():
    return {"ok": True, "service": "ventas_app"}
