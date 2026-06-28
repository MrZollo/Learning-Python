import tkinter as tk
from tkinter import messagebox
from datetime import datetime
from tkcalendar import DateEntry  # Import the DateEntry widget

class EmployeeRecordManagement:
    def __init__(self, root):
        self.root = root
        self.root.title("Employee Record Management")
        self.root.geometry("780x380")
        
        # Main frame
        self.main_frame = tk.Frame(root, padx=10, pady=10)
        self.main_frame.pack(fill=tk.BOTH, expand=True)
        
        # Title label
        self.title_label = tk.Label(
            self.main_frame, 
            text="EMPLOYEE RECORD MANAGEMENT",
            font=("Arial", 16, "bold")
        )
        self.title_label.grid(row=0, column=0, columnspan=4, pady=(0, 20))
        
        # Left side widgets
        self.left_frame = tk.Frame(self.main_frame)
        self.left_frame.grid(row=1, column=0, padx=10, sticky=tk.N)
        
        # Employee ID
        self.id_label = tk.Label(self.left_frame, text="Start ID:")
        self.id_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        self.id_entry = tk.Entry(self.left_frame, width=25)
        self.id_entry.grid(row=0, column=1, pady=5)
        
        # Name
        self.name_label = tk.Label(self.left_frame, text="Name:")
        self.name_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        self.name_entry = tk.Entry(self.left_frame, width=25)
        self.name_entry.grid(row=1, column=1, pady=5)
        
        # Designation
        self.designation_label = tk.Label(self.left_frame, text="Designation:")
        self.designation_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        self.designation_entry = tk.Entry(self.left_frame, width=25)
        self.designation_entry.grid(row=2, column=1, pady=5)
        
        # Right side widgets
        self.right_frame = tk.Frame(self.main_frame)
        self.right_frame.grid(row=1, column=1, padx=10, sticky=tk.N)
        
        # Address
        self.address_label = tk.Label(self.right_frame, text="Address:")
        self.address_label.grid(row=0, column=0, sticky=tk.W, pady=5)
        self.address_entry = tk.Entry(self.right_frame, width=25)
        self.address_entry.grid(row=0, column=1, pady=5)
        
        # Address Name
        self.address_name_label = tk.Label(self.right_frame, text="Address Name:")
        self.address_name_label.grid(row=1, column=0, sticky=tk.W, pady=5)
        self.address_name_entry = tk.Entry(self.right_frame, width=25)
        self.address_name_entry.grid(row=1, column=1, pady=5)
        
        # Contact Number
        self.contact_label = tk.Label(self.right_frame, text="Contact Number:")
        self.contact_label.grid(row=2, column=0, sticky=tk.W, pady=5)
        self.contact_entry = tk.Entry(self.right_frame, width=25)
        self.contact_entry.grid(row=2, column=1, pady=5)
        
        # Date Used - Now using DateEntry widget
        self.date_label = tk.Label(self.right_frame, text="Date Used:")
        self.date_label.grid(row=3, column=0, sticky=tk.W, pady=5)
        self.date_entry = DateEntry(
            self.right_frame,
            width=22,
            background='darkblue',
            foreground='white',
            borderwidth=2,
            date_pattern='yyyy-mm-dd'
        )
        self.date_entry.grid(row=3, column=1, pady=5)
        
        # Buttons frame
        self.buttons_frame = tk.Frame(self.main_frame)
        self.buttons_frame.grid(row=2, column=0, columnspan=2, pady=20)
        
        # Submit button
        self.submit_button = tk.Button(
            self.buttons_frame, 
            text="Submit", 
            width=12,
            command=self.submit_record
        )
        self.submit_button.grid(row=0, column=0, padx=10)
        
        # Clear button
        self.clear_button = tk.Button(
            self.buttons_frame, 
            text="Clear", 
            width=12,
            command=self.clear_fields
        )
        self.clear_button.grid(row=0, column=1, padx=10)
        
        # Exit button
        self.exit_button = tk.Button(
            self.buttons_frame, 
            text="Exit", 
            width=12,
            command=root.quit
        )
        self.exit_button.grid(row=0, column=2, padx=10)
    
    def submit_record(self):
        # Validate required fields
        if not self.id_entry.get() or not self.name_entry.get():
            messagebox.showerror("Error", "ID and Name are required fields!")
            return
        
        # Get the selected date from the DateEntry widget
        selected_date = self.date_entry.get_date()
        
        # Here you would normally save to a database or file
        # For this example, we'll just show a success message with the date
        messagebox.showinfo(
            "Success", 
            f"Employee registration successful.\nDate: {selected_date}"
        )
        
        # Clear fields after successful submission
        self.clear_fields()
    
    def clear_fields(self):
        self.id_entry.delete(0, tk.END)
        self.name_entry.delete(0, tk.END)
        self.designation_entry.delete(0, tk.END)
        self.address_entry.delete(0, tk.END)
        self.address_name_entry.delete(0, tk.END)
        self.contact_entry.delete(0, tk.END)
        # Reset date to current date
        self.date_entry.set_date(datetime.now())

if __name__ == "__main__":
    root = tk.Tk()
    app = EmployeeRecordManagement(root)
    root.mainloop()