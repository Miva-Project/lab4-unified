"""
Database initialization and data migration script.
Migrates data from Lab 2 (students) and Lab 3 (inventory) to SQLite database.
"""

import sys
from pathlib import Path

# Add parent directory to path for imports
parent_dir = Path(__file__).parent.parent
if str(parent_dir) not in sys.path:
    sys.path.insert(0, str(parent_dir))

from app.services.database import Database, set_database_path
from app.services.student_service import StudentService
from app.services.inventory_service import InventoryService
from app.models.student import StudentCreate
from app.models.inventory import InventoryItemCreate


def migrate_lab2_students():
    """
    Migrate student data from Lab 2.
    Note: Lab 2 uses in-memory storage, so we'll add the sample students
    that were in the original app.py.
    """
    print("Migrating Lab 2 student data...")
    service = StudentService()
    
    # Sample students from Lab 2 app.py
    students_to_add = [
        ("Blessing", 20.0),
        ("Praises", 30.0),
    ]
    
    for name, score in students_to_add:
        try:
            student_data = StudentCreate(name=name, score=score)
            service.create_student(student_data)
            print(f"  ✓ Added student: {name} (score: {score})")
        except Exception as e:
            print(f"  ✗ Failed to add student {name}: {e}")
    
    print(f"Migration complete. Total students: {service.count_students()}")


def migrate_lab3_inventory():
    """
    Migrate inventory data from Lab 3.
    Reads from the original inventory.py structure.
    """
    print("Migrating Lab 3 inventory data...")
    service = InventoryService()
    
    # Inventory items from Lab 3 inventory.py
    items_to_add = [
        ("Laptop", 15, 999.99),
        ("Mouse", 50, 29.99),
        ("Keyboard", 30, 79.99),
        ("Monitor", 20, 299.99),
        ("Webcam", 25, 89.99),
        ("Headphones", 40, 149.99),
        ("USB Drive", 100, 19.99),
        ("Tablet", 12, 499.99),
    ]
    
    for item_name, quantity, price in items_to_add:
        try:
            item_data = InventoryItemCreate(
                item_name=item_name,
                quantity=quantity,
                price=price
            )
            service.create_item(item_data)
            print(f"  ✓ Added item: {item_name} (qty: {quantity}, price: ${price:.2f})")
        except Exception as e:
            print(f"  ✗ Failed to add item {item_name}: {e}")
    
    print(f"Migration complete. Total items: {service.count_items()}")


def initialize_database(db_path: str = None):
    """
    Initialize the database and run migrations.
    
    Args:
        db_path: Optional path to database file. If None, uses default.
    """
    print("=" * 60)
    print("Database Initialization and Migration")
    print("=" * 60)
    print()
    
    # Set database path if provided
    if db_path:
        set_database_path(db_path)
    
    # Database tables are created automatically on first connection
    # Now migrate the data
    print()
    migrate_lab2_students()
    print()
    migrate_lab3_inventory()
    print()
    print("=" * 60)
    print("Migration completed successfully!")
    print("=" * 60)


if __name__ == "__main__":
    import os
    
    # Get database path from environment or use default
    db_path = os.getenv("DATABASE_PATH")
    initialize_database(db_path)

