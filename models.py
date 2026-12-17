from database import Base
from sqlalchemy import Column, Float, Integer, String


class OrderDB(Base):
  __tablename__ = "orders"

  id = Column(Integer, primary_key=True, index=True)
  customer_name = Column(String, nullable=False)
  phone = Column(String, nullable=False)
  product_type = Column(Integer, nullable=False)
  width = Column(Float, nullable=False)
  height = Column(Float, nullable=False)
  color = Column(Integer, nullable=False)
  mechanism = Column(Integer, nullable=False)
  total_price = Column(Float, nullable=False)