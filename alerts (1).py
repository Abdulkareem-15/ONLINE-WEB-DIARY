# alerts.py
from database import Database
import pharmacy as pharmacy_

class LowStockAlert:
    def __init__(self, pharmacy):
        self.pharmacy = pharmacy
        self.db = Database()
    
    def generate_alert(self):
        """Generate low stock alert"""
        low_stock_items = self.pharmacy.check_low_stock()
        if low_stock_items:
            alert_message = "LOW STOCK ALERT\n"
            alert_message += "-" * 30 + "\n"
            for item in low_stock_items:
                alert_message += f"{item.name}: Only {item.quantity_in_stock} units left!\n"
            return alert_message
        return "No low stock items found."
    
    def send_alert(self):
        """Send low stock alert"""
        alert = self.generate_alert()
        print(alert)
        # Here you could add email/SMS sending logic
        return alert

class ExpiryAlert:
    def __init__(self, pharmacy):
        self.pharmacy = pharmacy
        self.db = Database()
    
    def generate_alert(self):
        """Generate expiry alert"""
        expired_items = self.pharmacy.check_expired_medicines()
        if expired_items:
            alert_message = "EXPIRED MEDICINES ALERT\n"
            alert_message += "-" * 30 + "\n"
            for item in expired_items:
                alert_message += f"{item.name}: Expired on {item.expiry_date}\n"
            return alert_message
        return "No expired medicines found."

    def send_alert(self):
        """Send expiry alert"""
        alert = self.generate_alert()
        print(alert)
        # Here you could add email/SMS sending logic
        return alert
