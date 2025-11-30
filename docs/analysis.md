# Code Analysis & Reverse Engineering Report

## Overview
This document analyzes the code structure, dependencies, and architecture of Lab 2 (Student Management) and Lab 3 (Inventory Management) systems.

## Lab 2: Student Management System

### Code Structure

**Files:**
- `app.py` - Main application entry point
- `students.py` - Global students list (in-memory storage)
- `utils/helpers.py` - Student model and utility functions

### Functions & Classes

1. **Student Model** (`utils/helpers.py`)
   - Class: `Student(BaseModel)` - Pydantic model for validation
   - Fields: `name` (str, min_length=1), `score` (float, ge=0)

2. **Helper Functions** (`utils/helpers.py`)
   - `highest_score(students: List[Student]) -> float` - Returns max score
   - `lowest_score(students: List[Student]) -> float` - Returns min score
   - `average_score(students: List[Student]) -> float` - Calculates mean
   - `median_score(students: List[Student]) -> float` - Calculates median
   - `add_student(students_list, name, score)` - Adds validated student

3. **Main Application** (`app.py`)
   - `app()` - Main function that orchestrates student operations

### Dependencies
- `pydantic` - Data validation
- `statistics` (built-in) - Statistical calculations

### Code Smells & Issues

1. **High Coupling:**
   - Direct import of global `students` list from `students.py`
   - Tight coupling between `app.py` and `utils/helpers.py`

2. **Global State:**
   - `students = []` in `students.py` is a global mutable state
   - No data persistence (in-memory only)

3. **Missing Separation of Concerns:**
   - Business logic mixed with data access
   - No clear separation between models, controllers, and services

4. **Code Duplication:**
   - Similar patterns in score calculation functions
   - Could be abstracted into a generic statistics function

5. **No Error Handling:**
   - Limited error handling beyond Pydantic validation
   - No handling for empty lists in some edge cases

## Lab 3: Inventory Management System

### Code Structure

**Files:**
- `app.py` - Main application with inventory calculations
- `inventory.py` - Global inventory list (in-memory storage)
- `utils/helpers.py` - Helper functions for inventory analysis

### Functions & Classes

1. **Inventory Data** (`inventory.py`)
   - Global list: `inventory` - List of dictionaries with item_name, quantity, price

2. **Helper Functions** (`utils/helpers.py`)
   - `highest_stock_item()` - Returns item with max quantity
   - `lowest_stock_item()` - Returns item with min quantity
   - `get_item_by_name(item_name)` - Finds item by name (case-insensitive)
   - `get_total_items()` - Returns count of unique items

3. **Main Application** (`app.py`)
   - `calculate_item_value(item)` - Calculates quantity × price
   - `calculate_total_stock_value()` - Sums all item values
   - `format_item_line(item)` - Formats display string
   - `display_inventory_items()` - Prints all items
   - `display_header()` - Prints header
   - `display_footer(total_value)` - Prints footer with total
   - `main()` - Orchestrates inventory display

### Dependencies
- No external dependencies (pure Python)

### Code Smells & Issues

1. **High Coupling:**
   - Direct import of global `inventory` list
   - Helper functions directly access global state

2. **Global State:**
   - `inventory = [...]` is a global mutable list
   - No data persistence (in-memory only)

3. **Missing Type Safety:**
   - Uses dictionaries instead of typed models
   - No validation for item structure

4. **Mixed Concerns:**
   - Display logic mixed with business logic
   - No separation between data access and presentation

5. **Code Duplication:**
   - Similar patterns in helper functions
   - Could benefit from a unified item model

## Common Issues Across Both Labs

1. **No Data Persistence:**
   - Both systems use in-memory storage
   - Data is lost on application restart

2. **No API Layer:**
   - Both are command-line applications
   - No REST API for external access

3. **Limited Error Handling:**
   - Minimal error handling and validation
   - No proper exception management

4. **No Testing:**
   - No unit tests or integration tests
   - No test coverage

5. **Documentation:**
   - Limited inline documentation
   - No API documentation

## Module Dependencies

### Lab 2 Dependency Graph:
```
app.py
  ├── students.py (global list)
  └── utils/helpers.py
      ├── Student (model)
      └── statistics functions
```

### Lab 3 Dependency Graph:
```
app.py
  ├── inventory.py (global list)
  └── utils/helpers.py
      └── helper functions
```

## Areas for Improvement

1. **Architecture:**
   - Implement MVC or layered architecture
   - Separate models, controllers, and services

2. **Data Layer:**
   - Migrate to SQLite database
   - Implement proper data access layer

3. **API Layer:**
   - Create REST API using FastAPI
   - Add proper request/response models

4. **Error Handling:**
   - Implement comprehensive error handling
   - Add proper HTTP status codes

5. **Testing:**
   - Add unit tests for all functions
   - Add integration tests for API endpoints

6. **Documentation:**
   - Add comprehensive docstrings
   - Generate API documentation

7. **Type Safety:**
   - Use Pydantic models throughout
   - Add type hints to all functions

## Recommendations

1. **Unified Architecture:**
   - Combine both systems into a single application
   - Share common utilities and patterns

2. **Database Migration:**
   - Use SQLite for persistence
   - Create proper schema with relationships

3. **API Development:**
   - Implement FastAPI REST endpoints
   - Add OpenAPI/Swagger documentation

4. **Containerization:**
   - Create Dockerfile for application
   - Use Docker Compose for orchestration

5. **Code Quality:**
   - Apply DRY principle
   - Reduce coupling and improve cohesion
   - Add comprehensive type hints

