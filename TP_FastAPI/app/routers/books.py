# STEP 4 - routers: the endpoints. Read the request, call the service, choose the status.
from fastapi import APIRouter, HTTPException

from app.schemas.book import Book, BookIn
from app.services import book_service

router = APIRouter(prefix="/books", tags=["books"])


@router.get("")                       # example, already done
def list_books(author: str | None = None):
    return book_service.list_books(author)


# TODO: GET /books/{book_id}      -> the book, or 404
# TODO: POST /books               -> 201 and the new book, or 409 if the title exists
# TODO: DELETE /books/{book_id}   -> 204, or 404
