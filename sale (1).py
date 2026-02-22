# sale.py
from database import Database
from datetime import datetime

class Sale:
    def __init__(self, sale_id=None, total_amount=0.0, quantity_sold=0, 
                 sale_date=None, medicine_id=None, staff_id=None):
        self.sale_id = sale_id
        self.total_amount = total_amount
        self.quantity_sold = quantity_sold
        self.sale_date = sale_date or datetime.now()
        self.medicine_id = medicine_id
        self.staff_id = staff_id
        self.db = Database()
    
    def calculate_total(self):
        """Calculate total amount for the sale"""
        from staff_method import Medicine
        medicine = Medicine.get_by_id(self.medicine_id)
        if medicine:
            self.total_amount = medicine.price * self.quantity_sold
        return self.total_amount
    
    def save(self):
        """Save sale to database"""
        query = """
        INSERT INTO sale (total_amount, quantity_sold, sale_date, medicine_id, staff_id)
        VALUES (%s, %s, %s, %s, %s)
        """
        params = (self.total_amount, self.quantity_sold, self.sale_date, 
                 self.medicine_id, self.staff_id)
        cursor = self.db.execute_query(query, params)
        if cursor:
            self.sale_id = cursor.lastrowid
            cursor.close()
    
    @staticmethod
    def get_all():
        """Get all sales from database"""
        db = Database()
        sales_data = db.fetch_all("SELECT * FROM sale")
        sales = []
        for data in sales_data:
            sale = Sale(
                sale_id=data['sale_id'],
                total_amount=data['total_amount'],
                quantity_sold=data['quantity_sold'],
                sale_date=data['sale_date'],
                medicine_id=data['medicine_id'],
                staff_id=data['staff_id']
            )
            sales.append(sale)
        db.close()
        return sales