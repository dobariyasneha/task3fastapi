from app.models import Product, ProductCreate


class ProductRepository:
    def __init__(self):
        self._products: dict[int, Product] = {}
        self._next_id = 1

    async def get_all(self) -> list[Product]:
        return list(self._products.values())

    async def get_by_id(self, product_id: int) -> Product | None:
        return self._products.get(product_id)

    async def create(self, data: ProductCreate) -> Product:
        product = Product(id=self._next_id, **data.model_dump())
        self._products[self._next_id] = product
        self._next_id += 1
        return product


repository = ProductRepository()
