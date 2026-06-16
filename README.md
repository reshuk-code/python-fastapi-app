# Python FastAPI Application

This is a simple FastAPI application demonstrating basic CRUD operations for items.

## Features

- Create, Read, Update, and Delete items.
- Automatic interactive API documentation (Swagger UI).

## Technologies Used

- **Framework**: FastAPI
- **Language**: Python 3.9+

## Setup and Installation

### Prerequisites

- Python 3.9+
- `pip` (Python package installer)

### Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-username/python-fastapi-app.git
    cd python-fastapi-app
    ```
2.  Create a virtual environment and activate it:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows use `venv\Scripts\activate`
    ```
3.  Install dependencies:
    ```bash
    pip install -r requirements.txt
    ```
4.  Run the application:
    ```bash
    uvicorn app.main:app --reload
    ```

    The API documentation will be available at [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs).

## API Endpoints

- `GET /items/`: Get all items
- `GET /items/{item_id}`: Get a specific item by ID
- `POST /items/`: Create a new item
- `PUT /items/{item_id}`: Update an existing item
- `DELETE /items/{item_id}`: Delete an item

## Project Structure

```
python-fastapi-app/
├── app/
│   └── main.py
├── requirements.txt
└── README.md
```
