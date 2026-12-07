from pydantic import BaseModel, Field


class ProductCreate(BaseModel):
    name: str = Field(..., min_length=2, max_length=50)
    price: float = Field(..., gt=0, description="Price must be greater than 0")
    in_stock: bool = True


class Product(ProductCreate):
    id: int
