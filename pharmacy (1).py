# pharmacy.py
from database import Database
from medicine import Medicine
from staff import Staff
from datetime import date

class Pharmacy:
    def __init__(self, pharmacy_id=None, name="", location=""):
        self.pharmacy_id = pharmacy_id
        self.name = name
        self.location = location
        self.db = Database()
    
    def get_inventory(self):
        """Get all medicines in inventory"""
        return Medicine.get_all()
    
    def get_staff(self):
        """Get all staff members"""
        return Staff.get_all()
    
    def check_low_stock(self, threshold=10):
        """Check for medicines with low stock"""
        all_medicines = self.get_inventory()
        low_stock = [m for m in all_medicines if m.quantity_in_stock <= threshold]
        return low_stock
    
    def check_expired_medicines(self):
        """Check for expired medicines"""
        all_medicines = self.get_inventory()
        expired = [m for m in all_medicines if m.is_expired()]
        return expired
    
    def generate_report(self, report_type):
        """Generate different types of reports"""
        if report_type == "inventory":
            return self._generate_inventory_report()
        elif report_type == "expired":
            return self._generate_expired_report()
        elif report_type == "low_stock":
            return self._generate_low_stock_report()
        else:
            return None
    
    def _generate_inventory_report(self):
        """Generate inventory report"""
        medicines = self.get_inventory()
        report = "=== INVENTORY REPORT ===\n"
        report += f"Pharmacy: {self.name}\n"
        report += f"Location: {self.location}\n"
        report += f"Date: {date.today()}\n"
        report += "-" * 50 + "\n"
        
        total_value = 0
        for med in medicines:
            value = med.price * med.quantity_in_stock
            total_value += value
            report += f"{med.name}: {med.quantity_in_stock} units @ ${med.price:.2f} = ${value:.2f}\n"
        
        report += "-" * 50 + "\n"
        report += f"Total Inventory Value: ${total_value:.2f}\n"
        return report
    
    def _generate_expired_report(self):
        """Generate expired medicines report"""
        expired = self.check_expired_medicines()
        report = "=== EXPIRED MEDICINES REPORT ===\n"
        report += f"Pharmacy: {self.name}\n"
        report += f"Date: {date.today()}\n"
        report += "-" * 50 + "\n"
        
        for med in expired:
            report += f"{med.name}: Expired on {med.expiry_date}\n"
        
        report += "-" * 50 + "\n"
        report += f"Total Expired Medicines: {len(expired)}\n"
        return report
    
    def _generate_low_stock_report(self):
        """Generate low stock report"""
        low_stock = self.check_low_stock()
        report = "=== LOW STOCK REPORT ===\n"
        report += f"Pharmacy: {self.name}\n"
        report += f"Date: {date.today()}\n"
        report += "-" * 50 + "\n"
        
        for med in low_stock:
            report += f"{med.name}: {med.quantity_in_stock} units left\n"
        
        report += "-" * 50 + "\n"
        report += f"Total Low Stock Items: {len(low_stock)}\n"
        return report
    
    def add_medicine(self, medicine):
        """Add medicine to inventory"""
        medicine.save()
    
    def remove_medicine(self, medicine_id):
        """Remove medicine from inventory"""
        query = "DELETE FROM medicine WHERE medicine_id = %s"
        self.db.execute_query(query, (medicine_id,))
    
    def search_medicine(self, name):
        """Search for medicine by name"""
        medicines = self.db.fetch_all(
            "SELECT * FROM medicine WHERE name LIKE %s", 
            (f"%{name}%",)
        )
        
        results = []
        for data in medicines:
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
            results.append(medicine)
        return results
    
    def save(self):
        """Save pharmacy to database"""
        query = "INSERT INTO pharmacy (name, location) VALUES (%s, %s)"
        params = (self.name, self.location)
        cursor = self.db.execute_query(query, params)
        if cursor:
            self.pharmacy_id = cursor.lastrowid
            cursor.close()