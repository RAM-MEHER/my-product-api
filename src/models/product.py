from pydantic import BaseModel, Field
from typing import Optional
from uuid import UUID, uuid4

class ProductBase(BaseModel):
    name: str = Field(..., min_length=1, description="Name of the product")
    description: Optional[str] = Field(None, description="Detailed description")
    price: float = Field(..., gt=0, description="Price must be greater than zero")
    stock_quantity: int = Field(..., ge=0, description="Stock cannot be negative")

class ProductCreate(ProductBase):
    pass

class ProductUpdate(BaseModel):

    name: Optional[str] = None
    description: Optional[str] = None
    price: Optional[float] = Field(None, gt=0)
    stock_quantity: Optional[int] = Field(None, ge=0)

class Product(ProductBase):
    id: str = Field(default_factory=lambda: str(uuid4()))

    class Config:
        from_attributes = True