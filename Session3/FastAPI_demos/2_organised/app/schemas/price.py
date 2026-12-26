# Schemas: the shape of the data that enters and leaves the API.
from pydantic import BaseModel


class Product(BaseModel):
    """Body of POST /prices: the product to create."""

    name: str
    price: int


class NewPrice(BaseModel):
    """Body of PUT /prices/{name}: the new price."""

    price: int
