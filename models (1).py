from mysql import Column, Integer, String, Float, Boolean, Date, ForeignKey
from mysql.connector import relationship
from database import Base
from datetime import date


class Medicine(Base):
    __tablename__ = "medicines"

    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
    expiry_date = Column(Date, nullable=False)
    price = Column(Float, nullable=False)
    quantity = Column(Integer, default=0)
    prescription_required = Column(Boolean, default=False)

    sale_items = relationship("SaleItem", back_populates="medicine")
    stock_entries = relationship("StockEntry", back_populates="medicine")

    def is_expired(self):
        return self.expiry_date < date.today()


class Sale(Base):
    __tablename__ = "sales"

    id = Column(Integer, primary_key=True)
    sale_date = Column(Date, nullable=False)
    total_amount = Column(Float, default=0)

    items = relationship("SaleItem", back_populates="sale")


class SaleItem(Base):
    __tablename__ = "sale_items"

    id = Column(Integer, primary_key=True)
    sale_id = Column(Integer, ForeignKey("sales.id"))
    medicine_id = Column(Integer, ForeignKey("medicines.id"))
    quantity = Column(Integer)
    subtotal = Column(Float)

    sale = relationship("Sale", back_populates="items")
    medicine = relationship("Medicine", back_populates="sale_items")
    
    
class StockEntry(Base):
    __tablename__ = "stock_entries"

    id = Column(Integer, primary_key=True)
    medicine_id = Column(Integer, ForeignKey("medicines.id"))
    quantity_added = Column(Integer)
    entry_date = Column(Date, nullable=False)

    medicine = relationship("Medicine", back_populates="stock_entries")

   
    
    

