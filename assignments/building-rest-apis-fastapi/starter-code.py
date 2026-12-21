from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field

app = FastAPI()

# TODO: Add a Pydantic model named Book.
# class Book(BaseModel):
#     title: str = Field(min_length=1)
#     author: str = Field(min_length=1)

books = []
next_book_id = 1


@app.get("/")
def welcome():
    # TODO: Return a JSON welcome message.
    pass


@app.get("/health")
def health():
    # TODO: Return {"status": "ok"}.
    pass


# TODO: Add POST /books, GET /books, GET /books/{book_id},
# PUT /books/{book_id}, and DELETE /books/{book_id}.
