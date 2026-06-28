import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

db = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="payroll"
)
cursor = db.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS registration (
                id INT PRIMARY KEY,
                empname VARCHAR(255),
                mobile VARCHAR(15),
                salary DECIMAL(10, 2));''')

db.commit()

root = Tk()
root.title("My System - Employee Registration")
root.geometry("825x400")

Label(root, text="Employee ID").grid(row=0, column=1)
Label(root, text="Employee Name").grid(row=1, column=1)
Label(root, text="Mobile").grid(row=2, column=1)
Label(root, text="Salary (RM)").grid(row=3, column=1)

emp_id = Entry(root)
emp_name = Entry(root)
mobile = Entry(root)
salary = Entry(root)

emp_id.grid(row=0, column=2)
emp_name.grid(row=1, column=2)
mobile.grid(row=2, column=2)
salary.grid(row=3, column=2)

def add_employee():
    try:
        sql = "INSERT INTO registration (id, empname, mobile, salary) VALUES (%s, %s, %s, %s)"
        val = (emp_id.get(), emp_name.get(), mobile.get(), salary.get())
        cursor.execute(sql, val)
        db.commit()
        messagebox.showinfo("Information", "Employee added successfully!")
        clear_fields()
        refresh_table()
    except Exception as e:
        messagebox.showerror("Error", str(e))
        
def update_employee():
    try:
        sql = "UPDATE registration SET empname = %s, mobile = %s, salary = %s WHERE id = %s"
        val = (emp_name.get(), mobile.get(), salary.get(), emp_id.get())
        cursor.execute(sql, val)
        db.commit()
        messagebox.showinfo("Success", "Employee updated successfully!")
        clear_fields()
        refresh_table()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def delete_employee():
    try:
        sql = "DELETE FROM registration WHERE id = %s"
        val = (emp_id.get(),)
        cursor.execute(sql, val)
        db.commit()
        messagebox.showinfo("Information", "Record deleted successfully!")
        clear_fields()
        refresh_table()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def clear_fields():
    emp_id.delete(0, END)
    emp_name.delete(0, END)
    mobile.delete(0, END)
    salary.delete(0, END)

def refresh_table():
    for row in tree.get_children():
        tree.delete(row)
    cursor.execute("SELECT * FROM registration")
    for row in cursor.fetchall():
        tree.insert("", END, values=row)
        
Button(root, text="Add", command=add_employee).grid(row=5, column=0)
Button(root, text="Update", command=update_employee).grid(row=5, column=1)
Button(root, text="Delete", command=delete_employee).grid(row=5, column=2)
Button(root, text="Clear", command=clear_fields).grid(row=5, column=3)

columns = ("ID", "Name", "Mobile", "Salary")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)

tree.grid(row=6, column=0, columnspan=4, sticky="nsew", padx=10, pady=10)

refresh_table()

root.mainloop()