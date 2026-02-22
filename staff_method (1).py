# Add this method to the Staff class in staff.py
from database import Database
from staff import Staff


@staticmethod
def get_by_id(staff_id):
    """Get staff by ID"""
    db = Database()
    data = db.fetch_one("SELECT * FROM staff WHERE staff_id = %s", (staff_id,))
    db.close()
    if data:
        return Staff(
            staff_id=data['staff_id'],
            name=data['name'],
            role=data['role'],
            contact_info=data['contact_info']
        )
    return None