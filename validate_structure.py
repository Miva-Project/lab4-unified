#!/usr/bin/env python3
"""
Simple validation script to check project structure.
"""

import os
from pathlib import Path

def validate_structure():
    """Validate that all required files and directories exist."""
    base_path = Path(__file__).parent
    
    required_dirs = [
        "app",
        "app/models",
        "app/controllers",
        "app/services",
        "app/utils",
        "app/api",
        "app/api/routes",
        "migrations",
        "tests",
        "data",
        "docs",
        "docs/uml"
    ]
    
    required_files = [
        "app/main.py",
        "app/models/student.py",
        "app/models/inventory.py",
        "app/controllers/students.py",
        "app/controllers/inventory.py",
        "app/services/database.py",
        "app/services/student_service.py",
        "app/services/inventory_service.py",
        "app/api/routes/students.py",
        "app/api/routes/inventory.py",
        "migrations/init_db.py",
        "Dockerfile",
        "docker-compose.yml",
        "requirements.txt",
        "README.md",
        "docs/analysis.md"
    ]
    
    print("Validating project structure...")
    print("=" * 60)
    
    all_good = True
    
    # Check directories
    print("\nChecking directories:")
    for dir_path in required_dirs:
        full_path = base_path / dir_path
        if full_path.exists() and full_path.is_dir():
            print(f"  ✓ {dir_path}/")
        else:
            print(f"  ✗ {dir_path}/ (MISSING)")
            all_good = False
    
    # Check files
    print("\nChecking files:")
    for file_path in required_files:
        full_path = base_path / file_path
        if full_path.exists() and full_path.is_file():
            print(f"  ✓ {file_path}")
        else:
            print(f"  ✗ {file_path} (MISSING)")
            all_good = False
    
    print("\n" + "=" * 60)
    if all_good:
        print("✓ All required files and directories are present!")
        return 0
    else:
        print("✗ Some files or directories are missing.")
        return 1

if __name__ == "__main__":
    exit(validate_structure())

