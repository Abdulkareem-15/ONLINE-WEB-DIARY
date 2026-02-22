# medicine.py
from datetime import datetime, date
from database import Database

class Medicine:
    def __init__(self, medicine_id=None, name="", description=None,
                 price=0.0, quantity_in_stock=0, expiry_date=None, requires_prescription=False):
        self.medicine_id = medicine_id
        self.name = name
        self.description = description
        self.price = price
        self.quantity_in_stock = quantity_in_stock
        self.expiry_date = expiry_date
        self.requires_prescription = requires_prescription
        self.db = Database()
    
    def check_expiry_status(self):
        """Check if medicine is expired"""
        if not self.expiry_date:
            return False
        return self.expiry_date < date.today()
    
    def update_stock_quantity(self, qty):
        """Update stock quantity"""
        self.quantity_in_stock += qty
        query = "UPDATE medicine SET quantity_in_stock = %s WHERE medicine_id = %s"
        self.db.execute_query(query, (self.quantity_in_stock, self.medicine_id))
    
    def get_details(self):
        """Get medicine details as string"""
        expiry_status = "Expired" if self.check_expiry_status() else "Valid"
        prescription_needed = "Yes" if self.requires_prescription else "No"
        return f"""
        Medicine ID: {self.medicine_id}
        Name: {self.name}
        Description: {self.description}
        Manufacturer: {self.manufacturer}
        Price: ${self.price:.2f}
        Quantity in Stock: {self.quantity_in_stock}
        Expiry Date: {self.expiry_date}
        Expiry Status: {expiry_status}
        Prescription Required: {prescription_needed}
        """
    
    def is_expired(self):
        """Check if medicine is expired"""
        return self.check_expiry_status()
    
    def save(self):
        """Save medicine to database"""
        query = """
        INSERT INTO medicine (name, description, manufacturer, price, 
                             quantity_in_stock, expiry_date, requires_prescription)
        VALUES (%s, %s, %s, %s, %s, %s, %s)
        """
        params = (self.name, self.description, self.manufacturer, self.price, 
                 self.quantity_in_stock, self.expiry_date, self.requires_prescription)
        cursor = self.db.execute_query(query, params)
        if cursor:
            self.medicine_id = cursor.lastrowid
            cursor.close()
    
    @staticmethod
    def get_all():
        """Get all medicines from database"""
        db = Database()
        medicines_data = db.fetch_all("SELECT * FROM medicine")
        medicines = []
        for data in medicines_data:
            medicine = Medicine(
                medicine_id=data['medicine_id'],
                name=data['name'],
                description=data['description'],
                manufacturer=data['manufacturer'],
                price=data['price'],
                quantity_in_stock=data['quantity_in_stock'],
                expiry_date=data['expiry_date'],
                requires_prescription=data['requires_prescription']
            )
            medicines.append(medicine)
        db.close()
        return medicines
    
    @staticmethod
    def get_by_id(medicine_id):
        """Get medicine by ID"""
        db = Database()
        data = db.fetch_one("SELECT * FROM medicine WHERE medicine_id = %s", (medicine_id,))
        db.close()
        if data:
            return Medicine(
                medicine_id=data['medicine_id'],
                name=data['name'],
                description=data['description'],
                manufacturer=data['manufacturer'],
                price=data['price'],
                quantity_in_stock=data['quantity_in_stock'],
                expiry_date=data['expiry_date'],
                requires_prescription=data['requires_prescription']
            )
        return None