# STEP 3 - services: the logic. No route and no status code here.
from app.schemas.book import Book, BookIn
from app.utils.text import clean_text

BOOKS: dict = {}     # id -> Book   (our data, in memory)


def reset() -> None:
    """Put back the two starting books. Complete it after step 1."""
    BOOKS.clear()
    BOOKS[1] = Book(id=1, title="Une si longue lettre", author="Mariama Ba", year=1979)
    BOOKS[2] = Book(id=2, title="L'Aventure ambigue", author="Cheikh Hamidou Kane", year=1961)


reset()


def list_books(author: str | None = None) -> list:
    """All books; if author is given, only the books whose author contains it (ignore case)."""
    if author is None:
        return list(BOOKS.values())
    # on garde que les livres de l'auteur, lower() pour ignorer les majuscules
    resultat = []
    for livre in BOOKS.values():
        if author.lower() in livre.author.lower():
            resultat.append(livre)
    return resultat


def get_book(book_id: int):
    """The book with this id, or None."""
    return BOOKS.get(book_id)


def add_book(new: BookIn):
    """Clean the title and author, give a new id, store and return the Book.
    Return None if the title already exists (ignore case)."""
    titre = clean_text(new.title)
    # si le titre existe deja on ajoute pas
    for livre in BOOKS.values():
        if livre.title.lower() == titre.lower():
            return None
    # nouvel id = le plus grand id + 1, et si BOOKS est vide default=0 donc on commence a 1
    new_id = max(BOOKS, default=0) + 1
    livre = Book(id=new_id, title=titre, author=clean_text(new.author), year=new.year)
    BOOKS[new_id] = livre
    return livre


def delete_book(book_id: int) -> bool:
    """Remove the book. True if it existed, False otherwise."""
    return BOOKS.pop(book_id, None) is not None
