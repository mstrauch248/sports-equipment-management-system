# Sports Equipment Management System

[![Python CI](https://github.com/mstrauch248/sports-equipment-management-system/actions/workflows/ci.yaml/badge.svg?branch=master&event=push)](https://github.com/mstrauch248/sports-equipment-management-system/actions/workflows/ci.yaml)

## Project Overview

A Python-based application for managing sports equipment using a REST API, a PostgreSQL database and a desktop graphical user interface.

The project demonstrates backend development, relational database integration, object-oriented programming and client-server communication.

The backend and PostgreSQL database can be run in
separate containers using Docker and Docker Compose.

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
| Docker| Containerization|
| Docker Compose | Multi-container management|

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
├── .dockerignore
├── .env.backend.example
├── .env.postgres.example
├── compose.yaml
├── Dockerfile
├── requirements.txt
└── README.md
```

- `backend/`: REST API, database configuration and data model.
- `frontend/`: Tkinter-based desktop application.
- `tests/`: Automated tests for the backend, data model and GUI.

## Installation & Setup (without Docker)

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

## Installation & Setup (with Docker)

### Prerequisites

- Docker with Docker Compose
- Python 3.14 (tested version)
- Tkinter
- Git

A local PostgreSQL installation is not required,
as the database runs inside a Docker container.

### Steps 1–3: Prepare the local environment

Follow steps 1–3 from the installation without Docker.

### 4. Configure the environment variables

Create a `.env.backend` file in the project directory using
`.env.backend.example` as a template.

Create a `.env.postgres` file in the project directory using
`.env.postgres.example` as a template.

Replace the placeholder passwords with a secure password.
Ensure that `DB_PASSWORD` and `POSTGRES_PASSWORD` match.

Keep `DB_HOST` set to `db` to allow communication
between the backend and database containers.

The PostgreSQL database is created automatically
when the database container initializes a new volume.

### 5. Start the Docker containers

Run the following command from the project root:

```bash
docker compose up -d --build
```

This builds the backend image and starts both
the backend and PostgreSQL containers.

Verify that both containers are running:

```bash
docker compose ps
```

The REST API is available at:

http://127.0.0.1:5000

Docker must be running and port 5000 must be free.

### 6. Start the frontend

Open a second terminal, activate the virtual environment
and run:

```bash
python -m frontend.gui
```

Keep the backend running while using the desktop application.

### 7. Stop the Docker containers

To stop and remove the containers, run:

```bash
docker compose down
```

The database data is preserved in a persistent
Docker volume and remains available after restarting
the application.

**Warning:** Running `docker compose down -v`
removes the database volume and permanently deletes
all data stored in it.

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

Before running the tests, make sure a local PostgreSQL
instance is running and the database configuration
in `backend/.env` is available.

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

## Continuous Integration

This project uses GitHub Actions to automatically run the test suite on every push to the repository.

The CI workflow runs in an isolated Ubuntu environment and performs the following steps:

- Sets up Python 3.14.
- Starts a PostgreSQL 17 service container with a dedicated test database.
- Installs the required system and Python dependencies.
- Initializes the database tables.
- Provides a virtual display using Xvfb for Tkinter GUI testing.
- Executes all automated tests using pytest.

If any test fails, the CI workflow is marked as failed, providing immediate feedback on potential issues.

The CI status badge at the top of this README displays the latest push-triggered workflow status for the master branch.