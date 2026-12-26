# STEP 4 - routers: the endpoints. Read the request, call the service, choose the status.
from fastapi import APIRouter, HTTPException

from app.schemas.book import Book, BookIn
from app.services import book_service

router = APIRouter(prefix="/books", tags=["books"])


@router.get("")                       # example, already done
def list_books(author: str | None = None):
    return book_service.list_books(author)


@router.get("/{book_id}")
def get_book(book_id: int):
    livre = book_service.get_book(book_id)
    # le service renvoie None si le livre existe pas, donc ici on fait le 404
    if livre is None:
        raise HTTPException(status_code=404, detail="book not found")
    return livre


@router.post("", status_code=201)
def add_book(new: BookIn):
    livre = book_service.add_book(new)
    if livre is None:
        raise HTTPException(status_code=409, detail="book already exists")
    return livre


@router.delete("/{book_id}", status_code=204)
def delete_book(book_id: int):
    if not book_service.delete_book(book_id):
        raise HTTPException(status_code=404, detail="book not found")
