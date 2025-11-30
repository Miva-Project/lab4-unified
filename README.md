# Lab 4 – Re-Engineering & Migration

## Overview

This project is a unified FastAPI application that combines **Lab 2 (Student Management)** and **Lab 3 (Inventory Management)** into a single, modular, and scalable REST API with SQLite persistence and Docker Compose deployment.

## Project Structure

```
lab4-unified/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── models/
│   │   ├── __init__.py
│   │   ├── student.py       # Student Pydantic models
│   │   └── inventory.py     # InventoryItem Pydantic models
│   ├── controllers/
│   │   ├── __init__.py
│   │   ├── students.py      # Student business logic
│   │   └── inventory.py     # Inventory business logic
│   ├── services/
│   │   ├── __init__.py
│   │   ├── database.py      # SQLite database connection & setup
│   │   ├── student_service.py  # Student data access layer
│   │   └── inventory_service.py # Inventory data access layer
│   ├── utils/
│   │   ├── __init__.py
│   │   └── helpers.py       # Shared utility functions
│   └── api/
│       ├── __init__.py
│       ├── routes/
│       │   ├── __init__.py
│       │   ├── students.py  # Student REST endpoints
│       │   └── inventory.py # Inventory REST endpoints
│       └── dependencies.py  # Shared dependencies
├── migrations/
│   └── init_db.py          # Database initialization script
├── tests/
│   ├── __init__.py
│   ├── test_students.py
│   └── test_inventory.py
├── data/                    # SQLite database storage
├── docs/
│   ├── analysis.md         # Code analysis document
│   └── uml/                # UML diagrams
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
└── README.md
```

## Features

- **Unified Architecture**: Combines student and inventory management in one application
- **RESTful API**: FastAPI-based REST API with automatic OpenAPI documentation
- **SQLite Persistence**: Data stored in SQLite database instead of in-memory lists
- **Modular Design**: Clear separation of concerns (models, controllers, services, routes)
- **Type Safety**: Full type hints and Pydantic validation
- **Docker Support**: Containerized deployment with Docker Compose
- **Data Migration**: Automatic migration of data from Lab 2 and Lab 3

## Prerequisites

- Python 3.12+
- Docker and Docker Compose (for containerized deployment)
- pip (Python package manager)

## Installation

### Local Development

1. **Clone the repository** (if applicable) or navigate to the project directory:
   ```bash
   cd lab4-unified
   ```

2. **Create a virtual environment** (recommended):
   ```bash
   python3 -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```

3. **Install dependencies**:
   ```bash
   pip install -r requirements.txt
   ```

4. **Initialize the database**:
   ```bash
   python migrations/init_db.py
   ```

5. **Run the application**:
   ```bash
   uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
   ```

The API will be available at `http://localhost:8000`

### Docker Deployment

1. **Build and start containers**:
   ```bash
   docker-compose up --build
   ```

2. **Run in detached mode**:
   ```bash
   docker-compose up -d
   ```

3. **View logs**:
   ```bash
   docker-compose logs -f
   ```

4. **Stop containers**:
   ```bash
   docker-compose down
   ```

## API Documentation

Once the application is running, you can access:

- **Interactive API Docs (Swagger UI)**: http://localhost:8000/docs
- **Alternative API Docs (ReDoc)**: http://localhost:8000/redoc
- **OpenAPI JSON**: http://localhost:8000/openapi.json

## API Endpoints

### Students API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/students` | Get all students |
| GET | `/api/students/{id}` | Get student by ID |
| POST | `/api/students` | Create new student |
| PUT | `/api/students/{id}` | Update student |
| DELETE | `/api/students/{id}` | Delete student |
| GET | `/api/students/stats/summary` | Get statistics (highest, lowest, average, median) |

### Inventory API

| Method | Endpoint | Description |
|--------|----------|-------------|
| GET | `/api/inventory` | Get all inventory items |
| GET | `/api/inventory/{id}` | Get item by ID |
| POST | `/api/inventory` | Create new item |
| PUT | `/api/inventory/{id}` | Update item |
| DELETE | `/api/inventory/{id}` | Delete item |
| GET | `/api/inventory/stats/total-value` | Get total stock value |
| GET | `/api/inventory/stats/highest-stock` | Get item with highest stock |
| GET | `/api/inventory/stats/lowest-stock` | Get item with lowest stock |
| GET | `/api/inventory/stats/summary` | Get comprehensive statistics |

## Example API Usage

### Create a Student

```bash
curl -X POST "http://localhost:8000/api/students" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "score": 85.5
  }'
```

### Get All Students

```bash
curl "http://localhost:8000/api/students"
```

### Get Student Statistics

```bash
curl "http://localhost:8000/api/students/stats/summary"
```

### Create an Inventory Item

```bash
curl -X POST "http://localhost:8000/api/inventory" \
  -H "Content-Type: application/json" \
  -d '{
    "item_name": "Laptop",
    "quantity": 15,
    "price": 999.99
  }'
```

### Get Total Stock Value

```bash
curl "http://localhost:8000/api/inventory/stats/total-value"
```

## Database

The application uses SQLite for data persistence. The database file is stored in the `data/` directory:

- **Local development**: `data/app.db`
- **Docker**: `/app/data/app.db` (mounted as volume)

### Database Schema

**students table:**
- `id` (INTEGER PRIMARY KEY)
- `name` (TEXT NOT NULL)
- `score` (REAL NOT NULL, CHECK score >= 0)
- `created_at` (TIMESTAMP)

**inventory table:**
- `id` (INTEGER PRIMARY KEY)
- `item_name` (TEXT NOT NULL)
- `quantity` (INTEGER NOT NULL, CHECK quantity >= 0)
- `price` (REAL NOT NULL, CHECK price >= 0)
- `created_at` (TIMESTAMP)

## Architecture

### Layers

1. **API Layer** (`app/api/routes/`): FastAPI route handlers
2. **Controller Layer** (`app/controllers/`): Business logic and calculations
3. **Service Layer** (`app/services/`): Data access operations
4. **Model Layer** (`app/models/`): Pydantic models for validation

### Key Design Patterns

- **Repository Pattern**: Services abstract database operations
- **Dependency Injection**: Database connections injected via context managers
- **Separation of Concerns**: Clear boundaries between layers
- **DRY Principle**: Shared utilities and common patterns

## Testing

Run tests (when implemented):

```bash
pytest tests/
```

## Migration from Lab 2 & Lab 3

The migration script (`migrations/init_db.py`) automatically:

1. Creates database tables
2. Migrates sample students from Lab 2
3. Migrates inventory items from Lab 3

To run migration manually:

```bash
python migrations/init_db.py
```

## Troubleshooting

### Database Issues

If you encounter database errors:

1. Delete the database file: `rm data/app.db`
2. Re-run migration: `python migrations/init_db.py`

### Docker Issues

If containers fail to start:

1. Check logs: `docker-compose logs`
2. Rebuild: `docker-compose up --build`
3. Remove volumes: `docker-compose down -v`

### Port Already in Use

If port 8000 is already in use:

1. Change port in `docker-compose.yml`
2. Or stop the conflicting service

## Development

### Code Style

- Follow PEP 8 style guide
- Use type hints for all functions
- Add docstrings to all classes and functions

### Adding New Features

1. Create model in `app/models/`
2. Add service methods in `app/services/`
3. Add controller logic in `app/controllers/`
4. Create routes in `app/api/routes/`
5. Register routes in `app/main.py`

## License

This project is for educational purposes.

## Contributors

- Lab 4 - Re-Engineering & Migration Project

