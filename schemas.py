from pydantic import BaseModel
from typing import Optional

class CategoryCreate(BaseModel):
    name: str

class CategorySchema(BaseModel):
    id: int
    name: str
    class Config:
        from_attributes = True

class SupplierCreate(BaseModel):
    name: str
    contact: Optional[str] = "N/A"

class StockSchema(BaseModel):
    quantity: int
    class Config:
        from_attributes = True

class ProductCreate(BaseModel):
    name: str
    cost_price: float
    selling_price: float
    category_id: int
    supplier_id: int
    initial_stock: int

class ProductSchema(BaseModel):
    id: int
    name: str
    cost_price: float
    selling_price: float
    category: Optional[CategorySchema]
    stock: Optional[StockSchema]
    class Config:
        from_attributes = True