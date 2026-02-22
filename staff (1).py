# staff.py
from database import Database
from sale import Sale

class Staff:
    def __init__(self, staff_id=None, name="", role="", contact_info=""):
        self.staff_id = staff_id
        self.name = name
        self.role = role
        self.contact_info = contact_info
        self.db = Database()
    
    def process_sale(self, sale):
        """Process a sale"""
        if sale.medicine_id and sale.quantity_sold:
            from staff_method import Medicine
            medicine = Medicine.get_by_id(sale.medicine_id)
            
            if medicine and medicine.quantity_in_stock >= sale.quantity_sold:
                # Update stock
                medicine.update_stock_quantity(-sale.quantity_sold)
                
                # Save sale
                sale.staff_id = self.staff_id
                sale.calculate_total()
                sale.save()
                return True
        return False
    
    def manage_inventory(self):
        """Manage inventory - placeholder for inventory management logic"""
        pass
    
    def generate_reports(self):
        """Generate reports - placeholder for report generation logic"""
        pass
    
    def save(self):
        """Save staff to database"""
        query = "INSERT INTO staff (name, role, contact_info) VALUES (%s, %s, %s)"
        params = (self.name, self.role, self.contact_info)
        cursor = self.db.execute_query(query, params)
        if cursor:
            self.staff_id = cursor.lastrowid
            cursor.close()
    
    @staticmethod
    def get_all():
        """Get all staff from database"""
        db = Database()
        staff_data = db.fetch_all("SELECT * FROM staff")
        staff_list = []
        for data in staff_data:
            staff = Staff(
                staff_id=data['staff_id'],
                name=data['name'],
                role=data['role'],
                contact_info=data['contact_info']
            )
            staff_list.append(staff)
        db.close()
        return staff_list