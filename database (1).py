# database.py
import mysql.connector
from mysql.connector import Error


class Database:
    def __init__(self):
        self.connection = None
        self.connect()
        # Only attempt to create tables if connection was established
        connected = self.connection and getattr(
            self.connection, 'is_connected', lambda: False)()

        if connected:
            self.create_tables()
        else:
            print("Database not connected; skipping table creation.")
    
    def connect(self):
        """Establish database connection"""
        try:
            self.connection = mysql.connector.connect(
                host='localhost',
                database='pharmacy_db',
                user='root',  # Change this to your MySQL username
                password=''    # Change this to your MySQL password
            )
            if self.connection.is_connected():
                print("Connected to MySQL database")
        except Error as e:
            print(f"Error connecting to MySQL: {e}")
            self.create_database()
    
    def create_database(self):
        """Create database if it doesn't exist"""
        try:
            connection = mysql.connector.connect(
                host='localhost',
                user='root',  # Change this to your MySQL username
                password=''    # Change this to your MySQL password
            )
            cursor = connection.cursor()
            cursor.execute("CREATE DATABASE IF NOT EXISTS pharmacy_db")
            cursor.close()
            connection.close()
            self.connect()
        except Error as e:
            print(f"Error creating database: {e}")
    
    def create_tables(self):
        """Create necessary tables if they don't exist"""
        # Guard: ensure we have a valid connection before proceeding
        if not self.connection or not getattr(
                self.connection, 'is_connected', lambda: False)():
            print("Cannot create tables: no database connection available.")
            return

        try:
            cursor = self.connection.cursor()
            
            # Medicine table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS medicine (
                    medicine_id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    description TEXT,
                    manufacturer VARCHAR(255),
                    price FLOAT,
                    quantity_in_stock INT,
                    expiry_date DATE,
                    requires_prescription BOOLEAN
                )
            """)
            
            # Patient table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS patient (
                    patient_id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    date_of_birth DATE,
                    medical_history TEXT
                )
            """)
            
            # Prescription table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS prescription (
                    prescription_id INT AUTO_INCREMENT PRIMARY KEY,
                    issued_date DATE,
                    instructions TEXT,
                    patient_id INT,
                    is_valid BOOLEAN,
                    FOREIGN KEY (patient_id) REFERENCES patient(patient_id)
                )
            """)
            
            # Prescription_Medicine junction table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS prescription_medicine (
                    prescription_id INT,
                    medicine_id INT,
                    FOREIGN KEY (prescription_id) REFERENCES
                        prescription(prescription_id),
                    FOREIGN KEY (medicine_id) REFERENCES medicine(medicine_id),
                    PRIMARY KEY (prescription_id, medicine_id)
                )
            """)
            
            # Staff table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS staff (
                    staff_id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    role VARCHAR(100),
                    contact_info VARCHAR(255)
                )
            """)
            
            # Pharmacy table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS pharmacy (
                    pharmacy_id INT AUTO_INCREMENT PRIMARY KEY,
                    name VARCHAR(255) NOT NULL,
                    location VARCHAR(255)
                )
            """)
            
            # Sale table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS sale (
                    sale_id INT AUTO_INCREMENT PRIMARY KEY,
                    total_amount FLOAT,
                    quantity_sold INT,
                    sale_date DATETIME,
                    medicine_id INT,
                    staff_id INT,
                    FOREIGN KEY (medicine_id) REFERENCES medicine(medicine_id),
                    FOREIGN KEY (staff_id) REFERENCES staff(staff_id)
                )
            """)
            
            self.connection.commit()
            print("Tables created successfully")
            
        except Error as e:
            print(f"Error creating tables: {e}")
    
    def execute_query(self, query, params=None, commit=True):
        """Execute a query and return cursor"""
        try:
            if not self.connection or not getattr(
                    self.connection, 'is_connected', lambda: False)():
                print("Cannot execute query: no database connection.")
                return None

            cursor = self.connection.cursor(dictionary=True)
            if params:
                cursor.execute(query, params)
            else:
                cursor.execute(query)
            if commit:
                self.connection.commit()
            return cursor
        except Error as e:
            print(f"Error executing query: {e}")
            return None
    
    def fetch_all(self, query, params=None):
        """Fetch all results from a query"""
        cursor = self.execute_query(query, params, commit=False)
        if cursor:
            result = cursor.fetchall()
            cursor.close()
            return result
        return []
    
    def fetch_one(self, query, params=None):
        """Fetch one result from a query"""
        cursor = self.execute_query(query, params, commit=False)
        if cursor:
            result = cursor.fetchone()
            cursor.close()
            return result
        return None
    
    def close(self):
        """Close database connection"""
        if self.connection and self.connection.is_connected():
            self.connection.close()
            print("Database connection closed")
