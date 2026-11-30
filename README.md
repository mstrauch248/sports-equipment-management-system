# Sports Equipment Management System

## Project Overview

A Python-based application for managing sports equipment using a REST API, a PostgreSQL database and a desktop graphical user interface.

The project demonstrates backend development, relational database integration, object-oriented programming and client-server communication.

## Features

- Create, read, update and delete sports equipment (CRUD)
- Filter equipment by category
- Search equipment by name
- Persistent data storage using PostgreSQL
- Basic input validation
- REST API with JSON responses
- Desktop graphical user interface
- Database configuration using environment variables
- Automated tests with pytest

## Tech Stack

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Flask | REST API |
| PostgreSQL | Relational database |
| SQLAlchemy | Object-relational mapping (ORM) |
| psycopg | PostgreSQL driver |
| Tkinter | Desktop GUI |
| Requests | HTTP client |
| pytest | Automated testing |
| Git | Version control |

## Project Structure

```text
.
├── backend/
│   ├── app.py
│   ├── database.py
│   ├── item.py
│   └── .env.example
├── frontend/
│   └── gui.py
├── tests/
│   ├── test_backend.py
│   ├── test_gui.py
│   └── test_item.py
├── .gitignore
├── requirements.txt
└── README.md
```

- `backend/`: REST API, database configuration and data model.
- `frontend/`: Tkinter-based desktop application.
- `tests/`: Automated tests for the backend, data model and GUI.

## Installation & Setup

### Prerequisites

- Python 3.14 (tested version)
- PostgreSQL
- Git
- Tkinter

### 1. Clone the repository

```bash
git clone https://github.com/mstrauch248/sports-equipment-management-system.git
cd sports-equipment-management-system
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

Activate the virtual environment on Windows:

```powershell
.\.venv\Scripts\Activate.ps1
```

On Linux or macOS:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 4. Configure the database

Create a PostgreSQL database named `sportsequipment_db`.

Create a `.env` file inside the `backend/` directory
using `.env.example` as a template.

Configure the following environment variables:

```env
DB_HOST=localhost
DB_PORT=5432
DB_NAME=sportsequipment_db
DB_USER=postgres
DB_PASSWORD=your_password_here
```

Replace the placeholder password with your PostgreSQL password.

### 5. Start the backend

Run the following command from the project root:

```bash
python -m backend.app
```

The required database table is created automatically.

The REST API is available at:

http://127.0.0.1:5000

### 6. Start the frontend

Open a second terminal, activate the virtual environment
and run:

```bash
python -m frontend.gui
```

Keep the backend running while using the desktop application.

## API Endpoints

Base URL: `http://127.0.0.1:5000`

| Method | Endpoint | Description |
|---|---|---|
| GET | `/items` | Retrieve all items |
| GET | `/items/{id}` | Retrieve a specific item |
| GET | `/items/category/{category}` | Filter items by category |
| GET | `/items/search?name={name}` | Search items by exact name |
| POST | `/items` | Create a new item |
| PUT | `/items/{id}` | Update an existing item |
| DELETE | `/items/{id}` | Delete an item |

### Example Request

POST `/items`

Content-Type: `application/json`

```json
{
    "name": "Mountain Bike",
    "purchase_date": "2025-01-01",
    "manufacturer": "Cube",
    "category": "Bike"
}
```

The same JSON fields are required for PUT requests.

### HTTP Status Codes

| Status Code | Description |
|---|---|
| 200 | Successful request |
| 201 | Item successfully created |
| 400 | Missing or invalid input data |
| 404 | Item not found |

## Testing

The project includes automated tests using pytest.

Make sure PostgreSQL is running and the database
configuration is available before executing the tests.

Run all tests from the project root:

```bash
python -m pytest -v
```

The test suite covers:

- Backend API responses
- Required field validation
- Handling of unknown item IDs
- Item serialization
- Item validation
- GUI component initialization