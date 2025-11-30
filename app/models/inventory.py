"""
Inventory item model definitions for the application.
"""

from datetime import datetime
from typing import Optional
from pydantic import BaseModel, Field, ValidationError


class InventoryItemBase(BaseModel):
    """Base model for InventoryItem with common fields."""
    item_name: str = Field(..., min_length=1, description="Name of the inventory item")
    quantity: int = Field(..., ge=0, description="Quantity in stock (must be >= 0)")
    price: float = Field(..., ge=0, description="Price per unit (must be >= 0)")


class InventoryItemCreate(InventoryItemBase):
    """Model for creating a new inventory item."""
    pass


class InventoryItemUpdate(BaseModel):
    """Model for updating an existing inventory item."""
    item_name: Optional[str] = Field(None, min_length=1, description="Name of the inventory item")
    quantity: Optional[int] = Field(None, ge=0, description="Quantity in stock (must be >= 0)")
    price: Optional[float] = Field(None, ge=0, description="Price per unit (must be >= 0)")


class InventoryItem(InventoryItemBase):
    """
    Represents an inventory item with name, quantity, and price.
    
    Attributes:
        id (int): Unique identifier for the item
        item_name (str): Name of the inventory item
        quantity (int): Quantity in stock (must be >= 0)
        price (float): Price per unit (must be >= 0)
        created_at (datetime): Timestamp when the item was created
    """
    id: int = Field(..., description="Unique identifier for the item")
    created_at: datetime = Field(default_factory=datetime.now, description="Creation timestamp")
    
    class Config:
        """Pydantic configuration."""
        json_schema_extra = {
            "example": {
                "id": 1,
                "item_name": "Laptop",
                "quantity": 15,
                "price": 999.99,
                "created_at": "2024-01-01T12:00:00"
            }
        }


def validate_inventory_item(item_name: str, quantity: int, price: float) -> InventoryItemBase:
    """
    Validate inventory item data and return an InventoryItemBase model.
    
    Args:
        item_name: Name of the item
        quantity: Quantity in stock
        price: Price per unit
        
    Returns:
        InventoryItemBase: Validated inventory item model
        
    Raises:
        ValidationError: If validation fails
    """
    try:
        return InventoryItemBase(item_name=item_name, quantity=quantity, price=price)
    except ValidationError as e:
        raise ValidationError(f"Invalid inventory item data: {e}")

