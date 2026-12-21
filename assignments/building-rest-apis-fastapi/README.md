# 📘 Assignment: Building REST APIs with FastAPI

## 🎯 Objective

Build a small REST API with FastAPI that creates, retrieves, updates, and deletes in-memory book records using HTTP methods and JSON responses.

## 📝 Tasks

### 🛠️ Create the API and Health Route

#### Description
Use the starter code to create a FastAPI application and add an endpoint that confirms the API is running.

#### Requirements
Completed program should:

- Create a FastAPI application named `app`
- Add a `GET /` route that returns a JSON welcome message
- Add a `GET /health` route that returns `{"status": "ok"}`
- Run locally with `uvicorn starter-code:app --reload`

### 🛠️ Add Book Validation

#### Description
Define a Pydantic model for books and add an endpoint that creates a new book record.

#### Requirements
Completed program should:

- Define a `Book` model with string fields for `title` and `author`
- Require `title` and `author` to contain at least one character
- Add `POST /books` to accept a JSON book and add it to the in-memory list
- Return the created book with a unique integer `id`

### 🛠️ Retrieve and Filter Books

#### Description
Add endpoints that retrieve all books or a single book by its ID.

#### Requirements
Completed program should:

- Add `GET /books` that returns all stored books
- Add `GET /books/{book_id}` that returns the matching book
- Return a 404 response when the requested book ID does not exist
- Accept an optional `author` query parameter on `GET /books` and return only matching books

### 🛠️ Update and Delete Books

#### Description
Complete the API by adding endpoints that modify and remove book records.

#### Requirements
Completed program should:

- Add `PUT /books/{book_id}` to replace the title and author of an existing book
- Return a 404 response when the requested book ID does not exist
- Add `DELETE /books/{book_id}` to remove an existing book
- Return a clear success response after deletion
