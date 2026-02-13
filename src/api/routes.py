from fastapi import APIRouter, HTTPException, status
from typing import Optional

from src.models.product import Product, ProductCreate, ProductUpdate
from src.services.db import db
from src.services.cache import cache

router = APIRouter()

@router.post("/products", response_model=Product, status_code=status.HTTP_201_CREATED)
def create_product(product_in: ProductCreate):
    """
    Create a new product.
    """
    new_product = Product(**product_in.model_dump())
    

    saved_product = db.create_product(new_product)
    
    
    return saved_product

@router.get("/products/{product_id}", response_model=Product)
def get_product(product_id: str):
    """
    Get product by ID. Implements Cache-Aside pattern.
    """
    cached_data = cache.get_product(product_id)
    if cached_data:
        return Product(**cached_data)

    product = db.get_product(product_id)
    
    if not product:
        raise HTTPException(status_code=404, detail="Product not found")

    cache.set_product(product_id, product.model_dump())

    return product

@router.put("/products/{product_id}", response_model=Product)
def update_product(product_id: str, product_update: ProductUpdate):
    """
    Update a product. Invalidates cache on success.
    """

    updated_product = db.update_product(product_id, product_update)
    
    if not updated_product:
        raise HTTPException(status_code=404, detail="Product not found")

    cache.invalidate_product(product_id)

    return updated_product

@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_product(product_id: str):
    """
    Delete a product. Invalidates cache on success.
    """

    success = db.delete_product(product_id)
    
    if not success:
        raise HTTPException(status_code=404, detail="Product not found")

    cache.invalidate_product(product_id)

    return None