# STEP 1 - schemas: the shape of the data
from pydantic import BaseModel


class BookIn(BaseModel):      # what the client sends
    pass                      # TODO: title (text), author (text), year (integer)


class Book(BookIn):           # what the API returns: the same, plus an id
    pass                      # TODO: id (integer)
