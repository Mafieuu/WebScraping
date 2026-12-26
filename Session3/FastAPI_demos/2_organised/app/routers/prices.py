# Router: the endpoints. It reads the request, calls a service, chooses the status code.
from fastapi import APIRouter, HTTPException

from app.schemas.price import NewPrice, Product
from app.services import price_service

router = APIRouter(prefix="/prices", tags=["prices"])


def not_found():
    """Build the 404 error shared by several endpoints. The caller must raise it."""
    return HTTPException(status_code=404, detail="product not found")


@router.get("")
def list_prices(max_price: int | None = None):
    """List all the prices. With ?max_price=800, only the products priced 800 or less."""
    return price_service.list_prices(max_price)


@router.get("/{name}")
def get_price(name: str):
    """Get the price of one product. Answers 404 if the product does not exist."""
    price = price_service.get_price(name)
    if price is None:
        raise not_found()
    return {"name": name, "price": price}


@router.post("", status_code=201)
def add_product(product: Product):
    """Create a product from the JSON body (name and price).

    Answers 201 when created, 409 if it already exists, 422 if the body is invalid.
    """
    if not price_service.add_product(product.name, product.price):
        raise HTTPException(status_code=409, detail="product already exists")
    return product


@router.put("/{name}")
def change_price(name: str, new: NewPrice):
    """Change the price of an existing product. Answers 404 if it does not exist."""
    if not price_service.change_price(name, new.price):
        raise not_found()
    return {"name": name, "price": new.price}


@router.delete("/{name}", status_code=204)
def delete_product(name: str):
    """Delete a product. Answers 204 with no content, or 404 if it does not exist."""
    if not price_service.delete_product(name):
        raise not_found()
