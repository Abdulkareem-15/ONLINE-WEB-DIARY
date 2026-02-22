# patient.py
from database import Database
from datetime import datetime

class Patient:
    def __init__(self, patient_id=None, name="", date_of_birth=None, medical_history=""):
        self.patient_id = patient_id
        self.name = name
        self.date_of_birth = date_of_birth
        self.medical_history = medical_history
        self.db = Database()
    
    def get_prescriptions(self):
        """Get all prescriptions for this patient"""
        from prescription import Prescription
        prescriptions_data = self.db.fetch_all(
            "SELECT * FROM prescription WHERE patient_id = %s", 
            (self.patient_id,)
        )
        prescriptions = []
        for data in prescriptions_data:
            prescription = Prescription.get_by_id(data['prescription_id'])
            prescriptions.append(prescription)
        return prescriptions
    
    def save(self):
        """Save patient to database"""
        query = """
        INSERT INTO patient (name, date_of_birth, medical_history)
        VALUES (%s, %s, %s)
        """
        params = (self.name, self.date_of_birth, self.medical_history)
        cursor = self.db.execute_query(query, params)
        if cursor:
            self.patient_id = cursor.lastrowid
            cursor.close()
    
    @staticmethod
    def get_all():
        """Get all patients from database"""
        db = Database()
        patients_data = db.fetch_all("SELECT * FROM patient")
        patients = []
        for data in patients_data:
            patient = Patient(
                patient_id=data['patient_id'],
                name=data['name'],
                date_of_birth=data['date_of_birth'],
                medical_history=data['medical_history']
            )
            patients.append(patient)
        db.close()
        return patients
    
    @staticmethod
    def get_by_id(patient_id):
        """Get patient by ID"""
        db = Database()
        data = db.fetch_one("SELECT * FROM patient WHERE patient_id = %s", (patient_id,))
        db.close()
        if data:
            return Patient(
                patient_id=data['patient_id'],
                name=data['name'],
                date_of_birth=data['date_of_birth'],
                medical_history=data['medical_history']
            )
        return None