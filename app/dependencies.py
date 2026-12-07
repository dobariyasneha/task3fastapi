from app.database import ProductRepository, repository


async def get_repository() -> ProductRepository:
    return repository
