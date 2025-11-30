"""
Inventory controller with business logic for calculations and analysis.
"""

from typing import Dict, List, Optional
from app.models.inventory import InventoryItem
from app.services.inventory_service import InventoryService


class InventoryController:
    """
    Controller for inventory business logic and calculations.
    """
    
    def __init__(self):
        """Initialize the inventory controller with service layer."""
        self.service = InventoryService()
    
    def get_all_items(self) -> List[InventoryItem]:
        """
        Get all inventory items.
        
        Returns:
            List[InventoryItem]: List of all inventory items
        """
        return self.service.get_all_items()
    
    def get_item(self, item_id: int) -> InventoryItem:
        """
        Get an inventory item by ID.
        
        Args:
            item_id: The item's ID
            
        Returns:
            InventoryItem: The item
            
        Raises:
            ValueError: If item not found
        """
        item = self.service.get_item(item_id)
        if not item:
            raise ValueError(f"Inventory item with ID {item_id} not found")
        return item
    
    def create_item(self, item_name: str, quantity: int, price: float) -> InventoryItem:
        """
        Create a new inventory item.
        
        Args:
            item_name: Name of the item
            quantity: Quantity in stock
            price: Price per unit
            
        Returns:
            InventoryItem: The created item
        """
        from app.models.inventory import InventoryItemCreate
        item_data = InventoryItemCreate(item_name=item_name, quantity=quantity, price=price)
        return self.service.create_item(item_data)
    
    def update_item(self, item_id: int, item_name: str = None, quantity: int = None, price: float = None) -> InventoryItem:
        """
        Update an existing inventory item.
        
        Args:
            item_id: The item's ID
            item_name: Updated name (optional)
            quantity: Updated quantity (optional)
            price: Updated price (optional)
            
        Returns:
            InventoryItem: The updated item
            
        Raises:
            ValueError: If item not found
        """
        from app.models.inventory import InventoryItemUpdate
        update_data = InventoryItemUpdate(item_name=item_name, quantity=quantity, price=price)
        item = self.service.update_item(item_id, update_data)
        if not item:
            raise ValueError(f"Inventory item with ID {item_id} not found")
        return item
    
    def delete_item(self, item_id: int) -> bool:
        """
        Delete an inventory item.
        
        Args:
            item_id: The item's ID
            
        Returns:
            bool: True if deleted, False if not found
        """
        return self.service.delete_item(item_id)
    
    def calculate_item_value(self, item: InventoryItem) -> float:
        """
        Calculate the total value of a single inventory item.
        
        Args:
            item: The inventory item
            
        Returns:
            float: Item value (quantity × price)
        """
        return item.quantity * item.price
    
    def calculate_total_stock_value(self, items: List[InventoryItem] = None) -> float:
        """
        Calculate the total stock value of all inventory items.
        
        Args:
            items: List of inventory items. If None, fetches all items.
            
        Returns:
            float: Total stock value
        """
        if items is None:
            items = self.get_all_items()
        
        return sum(self.calculate_item_value(item) for item in items)
    
    def find_highest_stock_item(self, items: List[InventoryItem] = None) -> Optional[InventoryItem]:
        """
        Find the item with the highest quantity in stock.
        
        Args:
            items: List of inventory items. If None, fetches all items.
            
        Returns:
            Optional[InventoryItem]: Item with highest stock, or None if no items
        """
        if items is None:
            items = self.get_all_items()
        
        if not items:
            return None
        
        return max(items, key=lambda item: item.quantity)
    
    def find_lowest_stock_item(self, items: List[InventoryItem] = None) -> Optional[InventoryItem]:
        """
        Find the item with the lowest quantity in stock.
        
        Args:
            items: List of inventory items. If None, fetches all items.
            
        Returns:
            Optional[InventoryItem]: Item with lowest stock, or None if no items
        """
        if items is None:
            items = self.get_all_items()
        
        if not items:
            return None
        
        return min(items, key=lambda item: item.quantity)
    
    def get_item_by_name(self, item_name: str) -> Optional[InventoryItem]:
        """
        Get an inventory item by name (case-insensitive).
        
        Args:
            item_name: The item's name
            
        Returns:
            Optional[InventoryItem]: The item if found, None otherwise
        """
        return self.service.get_item_by_name(item_name)
    
    def get_total_items_count(self) -> int:
        """
        Get the total number of different items in inventory.
        
        Returns:
            int: Number of unique items
        """
        return self.service.count_items()
    
    def get_inventory_statistics(self) -> Dict:
        """
        Get comprehensive inventory statistics.
        
        Returns:
            Dict: Dictionary with total value, highest stock item, lowest stock item, and total items
        """
        items = self.get_all_items()
        highest = self.find_highest_stock_item(items)
        lowest = self.find_lowest_stock_item(items)
        
        result = {
            "total_stock_value": self.calculate_total_stock_value(items),
            "total_items": len(items),
            "highest_stock_item": {
                "id": highest.id,
                "item_name": highest.item_name,
                "quantity": highest.quantity,
                "price": highest.price,
                "value": self.calculate_item_value(highest)
            } if highest else None,
            "lowest_stock_item": {
                "id": lowest.id,
                "item_name": lowest.item_name,
                "quantity": lowest.quantity,
                "price": lowest.price,
                "value": self.calculate_item_value(lowest)
            } if lowest else None
        }
        
        return result

