"""
FastAPI routes for inventory management.
"""

from typing import List
from fastapi import APIRouter, HTTPException, status
from app.controllers.inventory import InventoryController
from app.models.inventory import InventoryItem, InventoryItemCreate, InventoryItemUpdate

router = APIRouter(prefix="/api/inventory", tags=["inventory"])
controller = InventoryController()


@router.get("", response_model=List[InventoryItem], summary="Get all inventory items")
async def get_all_items():
    """
    Retrieve all inventory items from the database.
    
    Returns:
        List[InventoryItem]: List of all inventory items
    """
    return controller.get_all_items()


@router.get("/{item_id}", response_model=InventoryItem, summary="Get item by ID")
async def get_item(item_id: int):
    """
    Retrieve a specific inventory item by ID.
    
    Args:
        item_id: The item's unique identifier
        
    Returns:
        InventoryItem: The item data
        
    Raises:
        HTTPException: 404 if item not found
    """
    try:
        return controller.get_item(item_id)
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )


@router.post("", response_model=InventoryItem, status_code=status.HTTP_201_CREATED, summary="Create new item")
async def create_item(item_data: InventoryItemCreate):
    """
    Create a new inventory item.
    
    Args:
        item_data: Item data (item_name, quantity, price)
        
    Returns:
        InventoryItem: The created item with ID and timestamp
    """
    try:
        return controller.create_item(
            item_data.item_name,
            item_data.quantity,
            item_data.price
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to create item: {str(e)}"
        )


@router.put("/{item_id}", response_model=InventoryItem, summary="Update item")
async def update_item(item_id: int, item_data: InventoryItemUpdate):
    """
    Update an existing inventory item.
    
    Args:
        item_id: The item's unique identifier
        item_data: Updated item data (only provided fields will be updated)
        
    Returns:
        InventoryItem: The updated item
        
    Raises:
        HTTPException: 404 if item not found
    """
    try:
        return controller.update_item(
            item_id,
            item_name=item_data.item_name,
            quantity=item_data.quantity,
            price=item_data.price
        )
    except ValueError as e:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=str(e)
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Failed to update item: {str(e)}"
        )


@router.delete("/{item_id}", status_code=status.HTTP_204_NO_CONTENT, summary="Delete item")
async def delete_item(item_id: int):
    """
    Delete an inventory item by ID.
    
    Args:
        item_id: The item's unique identifier
        
    Raises:
        HTTPException: 404 if item not found
    """
    success = controller.delete_item(item_id)
    if not success:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"Inventory item with ID {item_id} not found"
        )


@router.get("/stats/total-value", summary="Get total stock value")
async def get_total_stock_value():
    """
    Calculate and return the total stock value of all inventory items.
    
    Returns:
        Dict: Total stock value
    """
    total_value = controller.calculate_total_stock_value()
    return {"total_stock_value": total_value}


@router.get("/stats/highest-stock", summary="Get item with highest stock")
async def get_highest_stock_item():
    """
    Find and return the inventory item with the highest quantity in stock.
    
    Returns:
        InventoryItem: Item with highest stock quantity, or null if no items
    """
    item = controller.find_highest_stock_item()
    if item is None:
        return None
    return item


@router.get("/stats/lowest-stock", summary="Get item with lowest stock")
async def get_lowest_stock_item():
    """
    Find and return the inventory item with the lowest quantity in stock.
    
    Returns:
        InventoryItem: Item with lowest stock quantity, or null if no items
    """
    item = controller.find_lowest_stock_item()
    if item is None:
        return None
    return item


@router.get("/stats/summary", summary="Get comprehensive inventory statistics")
async def get_inventory_statistics():
    """
    Get comprehensive statistics for all inventory items.
    
    Returns:
        Dict: Statistics including total value, highest/lowest stock items, and total count
    """
    return controller.get_inventory_statistics()

