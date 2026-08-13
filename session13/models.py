from sqlalchemy.orm import declarative_base
from sqlalchemy import Column, Integer, String, Float
from database import get_db
from pydantic import BaseModel

Base = declarative_base()

class CreateProduct(BaseModel):
    name :str
    price :float


class Product(Base):
    __tablename__ = "products"
    id = Column(Integer, primary_key=True, index=True)
    name = Column(String(50), nullable=False)
    price = Column(Float, nullable=False)