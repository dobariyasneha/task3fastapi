from fastapi import Depends, FastAPI, HTTPException, status

from app.database import ProductRepository
from app.dependencies import get_repository
from app.models import Product, ProductCreate

app = FastAPI(
    title="Products API",
    description="Async FastAPI app with Pydantic validation and dependency injection",
    version="1.0.0",
)


@app.get("/products", response_model=list[Product], tags=["Products"])
async def list_products(repo: ProductRepository = Depends(get_repository)):
    return await repo.get_all()


@app.post(
    "/products",
    response_model=Product,
    status_code=status.HTTP_201_CREATED,
    tags=["Products"],
)
async def create_product(
    data: ProductCreate,
    repo: ProductRepository = Depends(get_repository),
):
    return await repo.create(data)


@app.get("/products/{product_id}", response_model=Product, tags=["Products"])
async def get_product(
    product_id: int,
    repo: ProductRepository = Depends(get_repository),
):
    product = await repo.get_by_id(product_id)
    if product is None:
        raise HTTPException(status_code=404, detail="Product not found")
    return product
