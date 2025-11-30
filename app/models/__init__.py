"""
Data models for the application.
"""

from .student import Student, StudentCreate, StudentUpdate
from .inventory import InventoryItem, InventoryItemCreate, InventoryItemUpdate

__all__ = [
    "Student",
    "StudentCreate",
    "StudentUpdate",
    "InventoryItem",
    "InventoryItemCreate",
    "InventoryItemUpdate",
]

