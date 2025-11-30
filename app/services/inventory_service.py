"""
Inventory service for data access operations.
"""

from datetime import datetime
from typing import List, Optional
from app.models.inventory import InventoryItem, InventoryItemCreate, InventoryItemUpdate
from app.services.database import get_database


class InventoryService:
    """
    Service layer for inventory data access operations.
    """
    
    def __init__(self):
        """Initialize the inventory service with database connection."""
        self.db = get_database()
    
    def create_item(self, item_data: InventoryItemCreate) -> InventoryItem:
        """
        Create a new inventory item in the database.
        
        Args:
            item_data: Inventory item data to create
            
        Returns:
            InventoryItem: The created item with ID and timestamp
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "INSERT INTO inventory (item_name, quantity, price) VALUES (?, ?, ?)",
                (item_data.item_name, item_data.quantity, item_data.price)
            )
            item_id = cursor.lastrowid
            conn.commit()
            
            # Fetch the created item
            return self.get_item(item_id)
    
    def get_item(self, item_id: int) -> Optional[InventoryItem]:
        """
        Get an inventory item by ID.
        
        Args:
            item_id: The item's ID
            
        Returns:
            Optional[InventoryItem]: The item if found, None otherwise
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, item_name, quantity, price, created_at FROM inventory WHERE id = ?",
                (item_id,)
            )
            row = cursor.fetchone()
            
            if row:
                created_at = row["created_at"]
                if isinstance(created_at, str):
                    try:
                        created_at = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                    except (ValueError, AttributeError):
                        created_at = datetime.fromisoformat(created_at)
                elif created_at is None:
                    created_at = datetime.now()
                return InventoryItem(
                    id=row["id"],
                    item_name=row["item_name"],
                    quantity=row["quantity"],
                    price=row["price"],
                    created_at=created_at
                )
            return None
    
    def get_all_items(self) -> List[InventoryItem]:
        """
        Get all inventory items from the database.
        
        Returns:
            List[InventoryItem]: List of all inventory items
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT id, item_name, quantity, price, created_at FROM inventory ORDER BY id")
            rows = cursor.fetchall()
            
            items = []
            for row in rows:
                created_at = row["created_at"]
                if isinstance(created_at, str):
                    try:
                        created_at = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                    except (ValueError, AttributeError):
                        created_at = datetime.fromisoformat(created_at)
                elif created_at is None:
                    created_at = datetime.now()
                items.append(InventoryItem(
                    id=row["id"],
                    item_name=row["item_name"],
                    quantity=row["quantity"],
                    price=row["price"],
                    created_at=created_at
                ))
            return items
    
    def update_item(self, item_id: int, item_data: InventoryItemUpdate) -> Optional[InventoryItem]:
        """
        Update an existing inventory item.
        
        Args:
            item_id: The item's ID
            item_data: Updated item data (only provided fields will be updated)
            
        Returns:
            Optional[InventoryItem]: The updated item if found, None otherwise
        """
        # Get existing item
        existing = self.get_item(item_id)
        if not existing:
            return None
        
        # Build update query dynamically based on provided fields
        updates = []
        values = []
        
        if item_data.item_name is not None:
            updates.append("item_name = ?")
            values.append(item_data.item_name)
        
        if item_data.quantity is not None:
            updates.append("quantity = ?")
            values.append(item_data.quantity)
        
        if item_data.price is not None:
            updates.append("price = ?")
            values.append(item_data.price)
        
        if not updates:
            return existing  # No updates provided
        
        values.append(item_id)
        
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                f"UPDATE inventory SET {', '.join(updates)} WHERE id = ?",
                values
            )
            conn.commit()
            
            return self.get_item(item_id)
    
    def delete_item(self, item_id: int) -> bool:
        """
        Delete an inventory item by ID.
        
        Args:
            item_id: The item's ID
            
        Returns:
            bool: True if item was deleted, False if not found
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("DELETE FROM inventory WHERE id = ?", (item_id,))
            conn.commit()
            return cursor.rowcount > 0
    
    def get_item_by_name(self, item_name: str) -> Optional[InventoryItem]:
        """
        Get an inventory item by name (case-insensitive).
        
        Args:
            item_name: The item's name
            
        Returns:
            Optional[InventoryItem]: The item if found, None otherwise
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute(
                "SELECT id, item_name, quantity, price, created_at FROM inventory WHERE LOWER(item_name) = LOWER(?)",
                (item_name,)
            )
            row = cursor.fetchone()
            
            if row:
                created_at = row["created_at"]
                if isinstance(created_at, str):
                    try:
                        created_at = datetime.fromisoformat(created_at.replace('Z', '+00:00'))
                    except (ValueError, AttributeError):
                        created_at = datetime.fromisoformat(created_at)
                elif created_at is None:
                    created_at = datetime.now()
                return InventoryItem(
                    id=row["id"],
                    item_name=row["item_name"],
                    quantity=row["quantity"],
                    price=row["price"],
                    created_at=created_at
                )
            return None
    
    def count_items(self) -> int:
        """
        Get the total count of inventory items.
        
        Returns:
            int: Total number of items
        """
        with self.db.get_connection() as conn:
            cursor = conn.cursor()
            cursor.execute("SELECT COUNT(*) as count FROM inventory")
            row = cursor.fetchone()
            return row["count"] if row else 0

