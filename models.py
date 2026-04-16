from sqlalchemy import Column, Integer, String, Float, ForeignKey
from sqlalchemy.orm import relationship
from database import Base

class Category(Base):
    __tablename__ = "categories"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, unique=True, nullable=False)
    products = relationship("Product", back_populates="category")

class Supplier(Base):
    __tablename__ = "suppliers"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    contact = Column(String, default="N/A")
    products = relationship("Product", back_populates="supplier")

class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    cost_price = Column(Float)
    selling_price = Column(Float)
    category_id = Column(Integer, ForeignKey("categories.id", ondelete="CASCADE"))
    supplier_id = Column(Integer, ForeignKey("suppliers.id", ondelete="CASCADE"))

    category = relationship("Category", back_populates="products", lazy="joined")
    supplier = relationship("Supplier", back_populates="products", lazy="joined")
    stock = relationship("Stock", back_populates="product", uselist=False, cascade="all, delete-orphan", lazy="joined")

class Stock(Base):
    __tablename__ = "stocks"
    id = Column(Integer, primary_key=True, index=True)
    product_id = Column(Integer, ForeignKey("products.id", ondelete="CASCADE"), unique=True)
    quantity = Column(Integer, default=0)
    product = relationship("Product", back_populates="stock")