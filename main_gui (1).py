import tkinter as tk
from tkinter import ttk, messagebox, scrolledtext
from datetime import datetime, date
from database import Database # type: ignore
from medicine import Medicine
from patient import Patient
from prescription import Prescription
from staff import Staff
from pharmacy import Pharmacy
from sale import Sale
from alerts import LowStockAlert, ExpiryAlert

class PharmacyManagementSystem:
    def __init__(self, root):
        self.root = root
        self.root.title("Pharmacy Management System")
        self.root.geometry("1200x700")
        
        # Create main pharmacy instance
        self.pharmacy = Pharmacy(name="City Pharmacy", location="Main Street")
        self.pharmacy.save()
        
        # Create notebook for tabs
        self.notebook = ttk.Notebook(root)
        self.notebook.pack(fill='both', expand=True, padx=10, pady=5)
        
        # Create tabs
        self.create_medicine_tab()
        self.create_patient_tab()
        self.create_prescription_tab()
        self.create_staff_tab()
        self.create_sales_tab()
        self.create_reports_tab()
        self.create_alerts_tab()
        
        # Initialize database
        self.db = Database()
    
    def create_medicine_tab(self):
        """Create medicine management tab"""
        medicine_frame = ttk.Frame(self.notebook)
        self.notebook.add(medicine_frame, text="Medicines")
        
        # Left frame for input
        left_frame = ttk.LabelFrame(medicine_frame, text="Add/Edit Medicine", padding=10)
        left_frame.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        
        # Input fields
        ttk.Label(left_frame, text="Name:").grid(row=0, column=0, sticky='w', pady=2)
        self.med_name = ttk.Entry(left_frame, width=30)
        self.med_name.grid(row=0, column=1, pady=2)
        
        ttk.Label(left_frame, text="Description:").grid(row=1, column=0, sticky='w', pady=2)
        self.med_desc = ttk.Entry(left_frame, width=30)
        self.med_desc.grid(row=1, column=1, pady=2)
        
        ttk.Label(left_frame, text="Price:").grid(row=3, column=0, sticky='w', pady=2)
        self.med_price = ttk.Entry(left_frame, width=30)
        self.med_price.grid(row=3, column=1, pady=2)
        
        ttk.Label(left_frame, text="Quantity:").grid(row=4, column=0, sticky='w', pady=2)
        self.med_qty = ttk.Entry(left_frame, width=30)
        self.med_qty.grid(row=4, column=1, pady=2)
        
        ttk.Label(left_frame, text="Expiry Date (YYYY-MM-DD):").grid(row=5, column=0, sticky='w', pady=2)
        self.med_expiry = ttk.Entry(left_frame, width=30)
        self.med_expiry.grid(row=5, column=1, pady=2)
        
        self.med_prescription = tk.BooleanVar()
        ttk.Checkbutton(left_frame, text="Requires Prescription", 
                       variable=self.med_prescription).grid(row=6, column=0, columnspan=2, pady=5)
        
        # Buttons
        button_frame = ttk.Frame(left_frame)
        button_frame.grid(row=7, column=0, columnspan=2, pady=10)
        
        ttk.Button(button_frame, text="Add Medicine", command=self.add_medicine).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Update Selected", command=self.update_medicine).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Delete Selected", command=self.delete_medicine).pack(side='left', padx=5)
        ttk.Button(button_frame, text="Clear Fields", command=self.clear_medicine_fields).pack(side='left', padx=5)
        
        # Right frame for list
        right_frame = ttk.LabelFrame(medicine_frame, text="Medicine List", padding=10)
        right_frame.pack(side='right', fill='both', expand=True, padx=5, pady=5)
        
        # Search frame
        search_frame = ttk.Frame(right_frame)
        search_frame.pack(fill='x', pady=5)
        
        ttk.Label(search_frame, text="Search:").pack(side='left')
        self.med_search = ttk.Entry(search_frame)
        self.med_search.pack(side='left', fill='x', expand=True, padx=5)
        ttk.Button(search_frame, text="Search", command=self.search_medicine).pack(side='left')
        
        # Treeview
        columns = ('ID', 'Name', 'Price', 'Quantity', 'Expiry', 'Prescription')
        self.med_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.med_tree.heading(col, text=col)
            self.med_tree.column(col, width=100)
        
        self.med_tree.pack(fill='both', expand=True)
        self.med_tree.bind('<<TreeviewSelect>>', self.on_medicine_select)
        
        # Scrollbar
        scrollbar = ttk.Scrollbar(right_frame, orient='vertical', command=self.med_tree.yview)
        scrollbar.pack(side='right', fill='y')
        self.med_tree.configure(yscrollcommand=scrollbar.set)
        
        # Load medicines
        self.load_medicines()
    
    def create_patient_tab(self):
        """Create patient management tab"""
        patient_frame = ttk.Frame(self.notebook)
        self.notebook.add(patient_frame, text="Patients")
        
        # Similar structure to medicine tab
        left_frame = ttk.LabelFrame(patient_frame, text="Add/Edit Patient", padding=10)
        left_frame.pack(side='left', fill='both', expand=True, padx=5, pady=5)
        
        ttk.Label(left_frame, text="Name:").grid(row=0, column=0, sticky='w', pady=2)
        self.patient_name = ttk.Entry(left_frame, width=30)
        self.patient_name.grid(row=0, column=1, pady=2)
        
        ttk.Label(left_frame, text="Date of Birth (YYYY-MM-DD):").grid(row=1, column=0, sticky='w', pady=2)
        self.patient_dob = ttk.Entry(left_frame, width=30)
        self.patient_dob.grid(row=1, column=1, pady=2)
        
        ttk.Label(left_frame, text="Medical History:").grid(row=2, column=0, sticky='w', pady=2)
        self.patient_history = scrolledtext.ScrolledText(left_frame, width=30, height=5)
        self.patient_history.grid(row=2, column=1, pady=2)
        
        ttk.Button(left_frame, text="Add Patient", command=self.add_patient).grid(row=3, column=0, columnspan=2, pady=10)
        
        # Right frame for list
        right_frame = ttk.LabelFrame(patient_frame, text="Patient List", padding=10)
        right_frame.pack(side='right', fill='both', expand=True, padx=5, pady=5)
        
        columns = ('ID', 'Name', 'Date of Birth', 'Medical History')
        self.patient_tree = ttk.Treeview(right_frame, columns=columns, show='headings', height=15)
        
        for col in columns:
            self.patient_tree.heading(col, text=col)
            self.patient_tree.column(col, width=150)
        
        self.patient_tree.pack(fill='both', expand=True)
        self.load_patients()
    
    def create_prescription_tab(self):
        """Create prescription management tab"""
        prescription_frame = ttk.Frame(self.notebook)
        self.notebook.add(prescription_frame, text="Prescriptions")
        
        # Patient selection
        ttk.Label(prescription_frame, text="Select Patient:").pack(pady=5)
        self.prescription_patient = ttk.Combobox(prescription_frame, state='readonly')
        self.prescription_patient.pack(pady=5)
        self.load_patient_names()
        
        # Instructions
        ttk.Label(prescription_frame, text="Instructions:").pack(pady=5)
        self.prescription_instructions = scrolledtext.ScrolledText(prescription_frame, height=5)
        self.prescription_instructions.pack(pady=5, fill='x', padx=10)
        
        # Medicine selection
        ttk.Label(prescription_frame, text="Select Medicines:").pack(pady=5)
        
        # Medicine list with checkboxes
        self.prescription_med_list = tk.Listbox(prescription_frame, selectmode='multiple', height=10)
        self.prescription_med_list.pack(pady=5, fill='x', padx=10)
        self.load_medicine_names()
        
        ttk.Button(prescription_frame, text="Create Prescription", 
                  command=self.create_prescription).pack(pady=10)
    
    def create_staff_tab(self):
        """Create staff management tab"""
        staff_frame = ttk.Frame(self.notebook)
        self.notebook.add(staff_frame, text="Staff")
        
        # Input fields
        input_frame = ttk.LabelFrame(staff_frame, text="Add Staff", padding=10)
        input_frame.pack(fill='x', padx=10, pady=5)
        
        ttk.Label(input_frame, text="Name:").grid(row=0, column=0, sticky='w', pady=2)
        self.staff_name = ttk.Entry(input_frame)
        self.staff_name.grid(row=0, column=1, pady=2, padx=5)
        
        ttk.Label(input_frame, text="Role:").grid(row=0, column=2, sticky='w', pady=2)
        self.staff_role = ttk.Combobox(input_frame, values=['Pharmacist', 'Technician', 'Cashier', 'Manager'])
        self.staff_role.grid(row=0, column=3, pady=2, padx=5)
        
        ttk.Label(input_frame, text="Contact Info:").grid(row=1, column=0, sticky='w', pady=2)
        self.staff_contact = ttk.Entry(input_frame, width=50)
        self.staff_contact.grid(row=1, column=1, columnspan=3, pady=2, padx=5, sticky='w')
        
        ttk.Button(input_frame, text="Add Staff", command=self.add_staff).grid(row=2, column=0, columnspan=4, pady=10)
        
        # Staff list
        list_frame = ttk.LabelFrame(staff_frame, text="Staff List", padding=10)
        list_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Name', 'Role', 'Contact Info')
        self.staff_tree = ttk.Treeview(list_frame, columns=columns, show='headings', height=10)
        
        for col in columns:
            self.staff_tree.heading(col, text=col)
            self.staff_tree.column(col, width=150)
        
        self.staff_tree.pack(fill='both', expand=True)
        self.load_staff()
    
    def create_sales_tab(self):
        """Create sales processing tab"""
        sales_frame = ttk.Frame(self.notebook)
        self.notebook.add(sales_frame, text="Sales")
        
        # Medicine selection
        ttk.Label(sales_frame, text="Select Medicine:").pack(pady=5)
        self.sale_medicine = ttk.Combobox(sales_frame, state='readonly')
        self.sale_medicine.pack(pady=5)
        self.load_medicine_names_for_sale()
        
        # Quantity
        ttk.Label(sales_frame, text="Quantity:").pack(pady=5)
        self.sale_quantity = ttk.Entry(sales_frame)
        self.sale_quantity.pack(pady=5)
        
        # Staff selection
        ttk.Label(sales_frame, text="Staff Member:").pack(pady=5)
        self.sale_staff = ttk.Combobox(sales_frame, state='readonly')
        self.sale_staff.pack(pady=5)
        self.load_staff_names()
        
        # Process button
        ttk.Button(sales_frame, text="Process Sale", command=self.process_sale).pack(pady=10)
        
        # Sales history
        history_frame = ttk.LabelFrame(sales_frame, text="Sales History", padding=10)
        history_frame.pack(fill='both', expand=True, padx=10, pady=5)
        
        columns = ('ID', 'Medicine', 'Quantity', 'Total', 'Date', 'Staff')
        self.sales_tree = ttk.Treeview(history_frame, columns=columns, show='headings', height=8)
        
        for col in columns:
            self.sales_tree.heading(col, text=col)
            self.sales_tree.column(col, width=120)
        
        self.sales_tree.pack(fill='both', expand=True)
        self.load_sales_history()
    
    def create_reports_tab(self):
        """Create reports tab"""
        reports_frame = ttk.Frame(self.notebook)
        self.notebook.add(reports_frame, text="Reports")
        
        # Report type selection
        ttk.Label(reports_frame, text="Select Report Type:").pack(pady=10)
        
        self.report_type = tk.StringVar()
        ttk.Radiobutton(reports_frame, text="Inventory Report", 
                       variable=self.report_type, value="inventory").pack()
        ttk.Radiobutton(reports_frame, text="Expired Medicines Report", 
                       variable=self.report_type, value="expired").pack()
        ttk.Radiobutton(reports_frame, text="Low Stock Report", 
                       variable=self.report_type, value="low_stock").pack()
        
        ttk.Button(reports_frame, text="Generate Report", 
                  command=self.generate_report).pack(pady=10)
        
        # Report display
        self.report_text = scrolledtext.ScrolledText(reports_frame, height=20)
        self.report_text.pack(fill='both', expand=True, padx=10, pady=5)
    
    def create_alerts_tab(self):
        """Create alerts tab"""
        alerts_frame = ttk.Frame(self.notebook)
        self.notebook.add(alerts_frame, text="Alerts")
        
        # Alert buttons
        ttk.Button(alerts_frame, text="Check Low Stock", 
                  command=self.check_low_stock).pack(pady=10)
        ttk.Button(alerts_frame, text="Check Expired Medicines", 
                  command=self.check_expired).pack(pady=10)
        
        # Alert display
        self.alert_text = scrolledtext.ScrolledText(alerts_frame, height=20)
        self.alert_text.pack(fill='both', expand=True, padx=10, pady=5)
    
    # ==================== Medicine Functions ====================
    
    def add_medicine(self):
        """Add new medicine"""
        try:
            medicine = medicine(
                name=self.med_name.get(),
                description=self.med_desc.get(),
                manufacturer=self.med_manu.get(),
                price=float(self.med_price.get()),
                quantity_in_stock=int(self.med_qty.get()),
                expiry_date=datetime.strptime(self.med_expiry.get(), '%Y-%m-%d').date(),
                requires_prescription=self.med_prescription.get()
            )
            medicine.save()
            self.pharmacy.add_medicine(medicine)
            messagebox.showinfo("Success", "Medicine added successfully!")
            self.clear_medicine_fields()
            self.load_medicines()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add medicine: {str(e)}")
    
    def load_medicines(self):
        """Load medicines into treeview"""
        # Clear existing items
        for item in self.med_tree.get_children():
            self.med_tree.delete(item)
        
        # Load medicines
        medicines = Medicine.get_all()
        for med in medicines:
            self.med_tree.insert('', 'end', values=(
                med.medicine_id,
                med.name,
                med.manufacturer,
                f"${med.price:.2f}",
                med.quantity_in_stock,
                med.expiry_date,
                "Yes" if med.requires_prescription else "No"
            ))
    
    def search_medicine(self):
        """Search medicines by name"""
        search_term = self.med_search.get()
        if search_term:
            results = self.pharmacy.search_medicine(search_term)
            # Clear existing items
            for item in self.med_tree.get_children():
                self.med_tree.delete(item)
            
            # Show search results
            for med in results:
                self.med_tree.insert('', 'end', values=(
                    med.medicine_id,
                    med.name,
                    med.manufacturer,
                    f"${med.price:.2f}",
                    med.quantity_in_stock,
                    med.expiry_date,
                    "Yes" if med.requires_prescription else "No"
                ))
        else:
            self.load_medicines()
    
    def on_medicine_select(self, event):
        """Handle medicine selection"""
        selected = self.med_tree.selection()
        if selected:
            item = self.med_tree.item(selected[0])
            values = item['values']
            
            # Populate fields
            self.med_name.delete(0, tk.END)
            self.med_name.insert(0, values[1])
            
            med = Medicine.get_by_id(values[0])
            if med:
                self.med_desc.delete(0, tk.END)
                self.med_desc.insert(0, med.description)
                
                self.med_manu.delete(0, tk.END)
                self.med_manu.insert(0, values[2])
                
                self.med_price.delete(0, tk.END)
                self.med_price.insert(0, float(values[3].replace('$', '')))
                
                self.med_qty.delete(0, tk.END)
                self.med_qty.insert(0, values[4])
                
                self.med_expiry.delete(0, tk.END)
                self.med_expiry.insert(0, values[5])
                
                self.med_prescription.set(values[6] == "Yes")
    
    def update_medicine(self):
        """Update selected medicine"""
        selected = self.med_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a medicine to update")
            return
        
        try:
            item = self.med_tree.item(selected[0])
            medicine_id = item['values'][0]
            
            medicine = Medicine.get_by_id(medicine_id)
            if medicine:
                medicine.name = self.med_name.get()
                medicine.description = self.med_desc.get()
                medicine.manufacturer = self.med_manu.get()
                medicine.price = float(self.med_price.get())
                medicine.quantity_in_stock = int(self.med_qty.get())
                medicine.expiry_date = datetime.strptime(self.med_expiry.get(), '%Y-%m-%d').date()
                medicine.requires_prescription = self.med_prescription.get()
                
                # Update in database
                query = """
                UPDATE medicine SET name=%s, description=%s, manufacturer=%s, 
                price=%s, quantity_in_stock=%s, expiry_date=%s, requires_prescription=%s
                WHERE medicine_id=%s
                """
                self.db.execute_query(query, (
                    medicine.name, medicine.description, medicine.manufacturer,
                    medicine.price, medicine.quantity_in_stock, medicine.expiry_date,
                    medicine.requires_prescription, medicine.medicine_id
                ))
                
                messagebox.showinfo("Success", "Medicine updated successfully!")
                self.clear_medicine_fields()
                self.load_medicines()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to update medicine: {str(e)}")
    
    def delete_medicine(self):
        """Delete selected medicine"""
        selected = self.med_tree.selection()
        if not selected:
            messagebox.showwarning("Warning", "Please select a medicine to delete")
            return
        
        if messagebox.askyesno("Confirm", "Are you sure you want to delete this medicine?"):
            item = self.med_tree.item(selected[0])
            medicine_id = item['values'][0]
            
            self.pharmacy.remove_medicine(medicine_id)
            messagebox.showinfo("Success", "Medicine deleted successfully!")
            self.clear_medicine_fields()
            self.load_medicines()
    
    def clear_medicine_fields(self):
        """Clear medicine input fields"""
        self.med_name.delete(0, tk.END)
        self.med_desc.delete(0, tk.END)
        self.med_manu.delete(0, tk.END)
        self.med_price.delete(0, tk.END)
        self.med_qty.delete(0, tk.END)
        self.med_expiry.delete(0, tk.END)
        self.med_prescription.set(False)
    
    # ==================== Patient Functions ====================
    
    def add_patient(self):
        """Add new patient"""
        try:
            patient = Patient(
                name=self.patient_name.get(),
                date_of_birth=datetime.strptime(self.patient_dob.get(), '%Y-%m-%d').date(),
                medical_history=self.patient_history.get('1.0', tk.END).strip()
            )
            patient.save()
            messagebox.showinfo("Success", "Patient added successfully!")
            self.clear_patient_fields()
            self.load_patients()
            self.load_patient_names()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add patient: {str(e)}")
    
    def load_patients(self):
        """Load patients into treeview"""
        for item in self.patient_tree.get_children():
            self.patient_tree.delete(item)
        
        patients = Patient.get_all()
        for patient in patients:
            self.patient_tree.insert('', 'end', values=(
                patient.patient_id,
                patient.name,
                patient.date_of_birth,
                patient.medical_history[:50] + "..." if patient.medical_history and len(patient.medical_history) > 50 else patient.medical_history
            ))
    
    def clear_patient_fields(self):
        """Clear patient input fields"""
        self.patient_name.delete(0, tk.END)
        self.patient_dob.delete(0, tk.END)
        self.patient_history.delete('1.0', tk.END)
    
    def load_patient_names(self):
        """Load patient names for combobox"""
        patients = Patient.get_all()
        patient_names = [f"{p.patient_id} - {p.name}" for p in patients]
        self.prescription_patient['values'] = patient_names
    
    # ==================== Prescription Functions ====================
    
    def load_medicine_names(self):
        """Load medicine names for prescription list"""
        medicines = Medicine.get_all()
        self.prescription_med_list.delete(0, tk.END)
        for med in medicines:
            self.prescription_med_list.insert(tk.END, f"{med.medicine_id} - {med.name}")
    
    def create_prescription(self):
        """Create new prescription"""
        try:
            # Get patient
            patient_selection = self.prescription_patient.get()
            if not patient_selection:
                messagebox.showwarning("Warning", "Please select a patient")
                return
            
            patient_id = int(patient_selection.split(' - ')[0])
            
            # Create prescription
            prescription = Prescription(
                issued_date=date.today(),
                instructions=self.prescription_instructions.get('1.0', tk.END).strip(),
                patient_id=patient_id,
                is_valid=True
            )
            prescription.save()
            
            # Add selected medicines
            selected_indices = self.prescription_med_list.curselection()
            for index in selected_indices:
                med_text = self.prescription_med_list.get(index)
                medicine_id = int(med_text.split(' - ')[0])
                prescription.add_medicine(medicine_id)
            
            messagebox.showinfo("Success", "Prescription created successfully!")
            
            # Clear fields
            self.prescription_patient.set('')
            self.prescription_instructions.delete('1.0', tk.END)
            self.prescription_med_list.selection_clear(0, tk.END)
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to create prescription: {str(e)}")
    
    # ==================== Staff Functions ====================
    
    def add_staff(self):
        """Add new staff member"""
        try:
            staff = Staff(
                name=self.staff_name.get(),
                role=self.staff_role.get(),
                contact_info=self.staff_contact.get()
            )
            staff.save()
            messagebox.showinfo("Success", "Staff added successfully!")
            self.clear_staff_fields()
            self.load_staff()
            self.load_staff_names()
        except Exception as e:
            messagebox.showerror("Error", f"Failed to add staff: {str(e)}")
    
    def load_staff(self):
        """Load staff into treeview"""
        for item in self.staff_tree.get_children():
            self.staff_tree.delete(item)
        
        staff_list = Staff.get_all()
        for staff in staff_list:
            self.staff_tree.insert('', 'end', values=(
                staff.staff_id,
                staff.name,
                staff.role,
                staff.contact_info
            ))
    
    def clear_staff_fields(self):
        """Clear staff input fields"""
        self.staff_name.delete(0, tk.END)
        self.staff_role.set('')
        self.staff_contact.delete(0, tk.END)
    
    def load_staff_names(self):
        """Load staff names for combobox"""
        staff_list = Staff.get_all()
        staff_names = [f"{s.staff_id} - {s.name}" for s in staff_list]
        self.sale_staff['values'] = staff_names
    
    # ==================== Sales Functions ====================
    
    def load_medicine_names_for_sale(self):
        """Load medicine names for sale combobox"""
        medicines = Medicine.get_all()
        medicine_names = [f"{m.medicine_id} - {m.name} (${m.price:.2f})" for m in medicines]
        self.sale_medicine['values'] = medicine_names
    
    def process_sale(self):
        """Process a sale"""
        try:
            # Get selections
            med_selection = self.sale_medicine.get()
            staff_selection = self.sale_staff.get()
            
            if not med_selection or not staff_selection:
                messagebox.showwarning("Warning", "Please select medicine and staff")
                return
            
            medicine_id = int(med_selection.split(' - ')[0])
            staff_id = int(staff_selection.split(' - ')[0])
            quantity = int(self.sale_quantity.get())
            
            # Check if prescription required
            medicine = Medicine.get_by_id(medicine_id)
            if medicine.requires_prescription:
                # In a real system, you would check for valid prescription here
                if not messagebox.askyesno("Prescription Required", 
                                          "This medicine requires a prescription. Continue without prescription?"):
                    return
            
            # Create and process sale
            staff = Staff.get_by_id(staff_id)
            if staff:
                sale = Sale(
                    quantity_sold=quantity,
                    medicine_id=medicine_id,
                    staff_id=staff_id
                )
                
                if staff.process_sale(sale):
                    messagebox.showinfo("Success", f"Sale processed successfully!\nTotal: ${sale.total_amount:.2f}")
                    self.sale_medicine.set('')
                    self.sale_quantity.delete(0, tk.END)
                    self.sale_staff.set('')
                    self.load_medicines()  # Refresh medicine list
                    self.load_sales_history()
                else:
                    messagebox.showerror("Error", "Insufficient stock or invalid sale")
            
        except Exception as e:
            messagebox.showerror("Error", f"Failed to process sale: {str(e)}")
    
    def load_sales_history(self):
        """Load sales history into treeview"""
        for item in self.sales_tree.get_children():
            self.sales_tree.delete(item)
        
        sales = Sale.get_all()
        for sale in sales:
            medicine = Medicine.get_by_id(sale.medicine_id)
            staff = Staff.get_by_id(sale.staff_id)
            
            self.sales_tree.insert('', 'end', values=(
                sale.sale_id,
                medicine.name if medicine else "Unknown",
                sale.quantity_sold,
                f"${sale.total_amount:.2f}",
                sale.sale_date.strftime('%Y-%m-%d %H:%M'),
                staff.name if staff else "Unknown"
            ))
    
    # ==================== Report Functions ====================
    
    def generate_report(self):
        """Generate selected report"""
        report_type = self.report_type.get()
        if not report_type:
            messagebox.showwarning("Warning", "Please select a report type")
            return
        
        report = self.pharmacy.generate_report(report_type)
        self.report_text.delete('1.0', tk.END)
        self.report_text.insert('1.0', report)
    
    # ==================== Alert Functions ====================
    
    def check_low_stock(self):
        """Check and display low stock alerts"""
        alert = LowStockAlert(self.pharmacy)
        result = alert.send_alert()
        self.alert_text.delete('1.0', tk.END)
        self.alert_text.insert('1.0', result)
    
    def check_expired(self):
        """Check and display expired medicines alerts"""
        alert = ExpiryAlert(self.pharmacy)
        result = alert.send_alert()
        self.alert_text.delete('1.0', tk.END)
        self.alert_text.insert('1.0', result)

# ==================== Main Application ====================

if __name__ == "__main__":
    root = tk.Tk()
    app = PharmacyManagementSystem(root)
    root.mainloop()