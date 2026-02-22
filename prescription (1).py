# prescription.py
from database import Database
from datetime import datetime, date
from medicine import Medicine

class Prescription:
    def __init__(self, prescription_id=None, issued_date=None, instructions="", 
                 patient_id=None, is_valid=True):
        self.prescription_id = prescription_id
        self.issued_date = issued_date or date.today()
        self.instructions = instructions
        self.patient_id = patient_id
        self.is_valid = is_valid
        self.db = Database()
        self.medicines = []
    
    def is_valid_prescription(self):
        """Check if prescription is valid"""
        if not self.is_valid:
            return False
        # Check if prescription is not older than 6 months
        from datetime import timedelta
        if self.issued_date < date.today() - timedelta(days=180):
            return False
        return True
    
    def get_medicines(self):
        """Get medicines associated with this prescription"""
        medicines_data = self.db.fetch_all("""
            SELECT m.* FROM medicine m
            JOIN prescription_medicine pm ON m.medicine_id = pm.medicine_id
            WHERE pm.prescription_id = %s
        """, (self.prescription_id,))
        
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
        return medicines
    
    def add_medicine(self, medicine_id):
        """Add medicine to prescription"""
        query = "INSERT INTO prescription_medicine (prescription_id, medicine_id) VALUES (%s, %s)"
        self.db.execute_query(query, (self.prescription_id, medicine_id))
    
    def save(self):
        """Save prescription to database"""
        query = """
        INSERT INTO prescription (issued_date, instructions, patient_id, is_valid)
        VALUES (%s, %s, %s, %s)
        """
        params = (self.issued_date, self.instructions, self.patient_id, self.is_valid)
        cursor = self.db.execute_query(query, params)
        if cursor:
            self.prescription_id = cursor.lastrowid
            cursor.close()
    
    @staticmethod
    def get_by_id(prescription_id):
        """Get prescription by ID"""
        db = Database()
        data = db.fetch_one("SELECT * FROM prescription WHERE prescription_id = %s", (prescription_id,))
        db.close()
        if data:
            return Prescription(
                prescription_id=data['prescription_id'],
                issued_date=data['issued_date'],
                instructions=data['instructions'],
                patient_id=data['patient_id'],
                is_valid=data['is_valid']
            )
        return None