import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

conn = mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="payroll")

cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS registration (
                    id INT PRIMARY KEY,
                    empname VARCHAR(255),
                    mobile VARCHAR(15),
                    salary DECIMAL(10, 2));''')
conn.commit()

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

def add_employee():
    try:
        id_val = emp_id.get()
        name_val = emp_name.get()
        mobile_val = mobile.get()
        salary_val = salary.get()

        if not id_val or not name_val or not mobile_val or not salary_val:
            messagebox.showerror("Error", "Please fill in all fields.")
            
        else:
            sql = "INSERT INTO registration (id, empname, mobile, salary) VALUES (%s, %s, %s, %s)"
            val = (id_val, name_val, mobile_val, salary_val)
            cursor.execute(sql, val)
            conn.commit()
            messagebox.showinfo("Success", "Employee added successfully!")
            clear_fields()
            refresh_table()
            
    except Exception as e:
        messagebox.showerror("Error", str(e))

from tkinter import messagebox

def update_employee():
    try:
        id_val = emp_id.get()
        name_val = emp_name.get()
        mobile_val = mobile.get()
        salary_val = salary.get()

        if not id_val or not name_val or not mobile_val or not salary_val:
            messagebox.showerror("Error", "Please fill in all fields.")
        else:
            # Ask for confirmation before updating
            confirm = messagebox.askyesno("Confirm Update", "Are you sure you want to update Employee ID {}?".format(id_val))
            if confirm:
                sql = "UPDATE registration SET empname = %s, mobile = %s, salary = %s WHERE id = %s"
                val = (name_val, mobile_val, salary_val, id_val)
                cursor.execute(sql, val)
                conn.commit()
                messagebox.showinfo("Success", "Employee updated successfully!")
                clear_fields()
                refresh_table()
    except Exception as e:
        messagebox.showerror("Error", str(e))

def delete_employee():
    try:
        id_val = emp_id.get()

        if not id_val:
            messagebox.showerror("Error", "Please enter the Employee ID to delete.")
        else:
            sql = "DELETE FROM registration WHERE id = %s"
            val = (id_val,)
            cursor.execute(sql, val)
            conn.commit()
            messagebox.showinfo("Success", "Employee deleted successfully!")
            clear_fields()
            refresh_table()
    except Exception as e:
        messagebox.showerror("Error", str(e))

root = Tk()
root.title("My System - Employee Registration")
root.geometry("850x560")

Tajuk = Label(root, text="Employee Registration")
Tajuk.place(x=250, y=10)
Tajuk.config(font=("Courier", 20))

Label(root, text="Employee ID", anchor="w").place(x=40, y=60)
Label(root, text="Employee Name", anchor="w").place(x=40, y=100)
Label(root, text="Mobile", anchor="w").place(x=40, y=140)
Label(root, text="Salary (RM)", anchor="w").place(x=40, y=180)  

emp_id = Entry(root)
emp_name = Entry(root)
mobile = Entry(root)
salary = Entry(root)

emp_id.place(x=200, y=60)
emp_name.place(x=200, y=100)
mobile.place(x=200, y=140)
salary.place(x=200, y=180)

Button(root, text="Add", command=add_employee).place(x=40, y=220, width=70, height=30)
Button(root, text="Update", command=update_employee).place(x=120, y=220, width=70, height=30)
Button(root, text="Delete", command=delete_employee).place(x=200, y=220, width=70, height=30)
Button(root, text="Clear", command=clear_fields).place(x=280, y=220, width=70, height=30)

columns = ("ID", "Name", "Mobile", "Salary")
tree = ttk.Treeview(root, columns=columns, show="headings")
for col in columns:
    tree.heading(col, text=col)

tree.place(x=40, y=260, width=770, height=250)

refresh_table()

root.mainloop()