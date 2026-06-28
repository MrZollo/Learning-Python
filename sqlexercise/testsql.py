from tkinter import *
import mysql.connector
from tkinter import messagebox

# ---- Step 2: Database configuration ----
# Connect to MySQL database
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    passwd="",
    database="db1"
)
cursor = conn.cursor()

# Create table if it doesn't exist
cursor.execute('''CREATE TABLE IF NOT EXISTS contacts (
                num INT AUTO_INCREMENT PRIMARY KEY,
                fname VARCHAR(255),
                lname VARCHAR(255),
                email VARCHAR(255))''')
conn.commit()

# ---- Step 7: Clear fields function ----
def clear_fields():
    Enum.delete(0, END)
    Efname.delete(0, END)
    Elname.delete(0, END)
    Eemail.delete(0, END)

# ---- Step 3: Add function ----
def add_data():
    f = Efname.get()
    l = Elname.get()
    e = Eemail.get()

    if f == "" or l == "" or e == "":
        messagebox.showerror("Error", "Please fill in all fields.")
    else:
        cursor.execute("INSERT INTO contacts(fname, lname, email) VALUES (%s, %s, %s)", (f, l, e))
        conn.commit()
        messagebox.showinfo("Success", "Contact added successfully.")
        clear_fields()

# ---- Step 4: Update function ----
def update_data():
    n = Enum.get()
    f = Efname.get()
    l = Elname.get()
    e = Eemail.get()

    if n == "" or f == "" or l == "" or e == "":
        messagebox.showerror("Error", "Please fill in all fields.")
    else:
        cursor.execute("UPDATE contacts SET fname=%s, lname=%s, email=%s WHERE num=%s", (f, l, e, n))
        conn.commit()
        messagebox.showinfo("Success", "Contact updated successfully.")
        clear_fields()

# ---- Step 5: Delete function ----
def delete_data():
    n = Enum.get()

    if n == "":
        messagebox.showerror("Error", "Please enter the number to delete.")
    else:
        cursor.execute("DELETE FROM contacts WHERE num=%s", (n,))
        conn.commit()
        messagebox.showinfo("Success", "Contact deleted successfully.")
        clear_fields()

# ---- Step 6: Search function ----
def search_data():
    n = Enum.get()

    if n == "":
        messagebox.showerror("Error", "Please enter the number to search.")
    else:
        cursor.execute("SELECT * FROM contacts WHERE num=%s", (n,))
        result = cursor.fetchone()
        if result:
            Enum.delete(0, END)
            Enum.insert(0, result[0])
            Efname.delete(0, END)
            Efname.insert(0, result[1])
            Elname.delete(0, END)
            Elname.insert(0, result[2])
            Eemail.delete(0, END)
            Eemail.insert(0, result[3])
        else:
            messagebox.showerror("Error", "No contact found with that number.")
            clear_fields()

# ---- Step 1: GUI start ----
r = Tk()
r.geometry('400x400')
r.title('Contact Management')
r.configure(bg='green')

# Labels
num = Label(r, text='Number')
num.place(x=20, y=20)
fname = Label(r, text='First Name')
fname.place(x=20, y=60)
lname = Label(r, text='Last Name')
lname.place(x=20, y=100)
email = Label(r, text='Email')
email.place(x=20, y=140)

# Entry fields
Enum = Entry(r)
Enum.place(x=100, y=20)
Efname = Entry(r)
Efname.place(x=100, y=60)
Elname = Entry(r)
Elname.place(x=100, y=100)
Eemail = Entry(r)
Eemail.place(x=100, y=140)

# Buttons
insertitem = Button(r, text='Insert', bg='white', command=add_data)
insertitem.place(x=20, y=200)

updateitem = Button(r, text='Update', bg='white', command=update_data)
updateitem.place(x=100, y=200)

deleteitem = Button(r, text='Delete', bg='white', command=delete_data)
deleteitem.place(x=180, y=200)

searchitem = Button(r, text='Search', bg='white', command=search_data)
searchitem.place(x=260, y=200)

clearbtn = Button(r, text='Clear', bg='white', command=clear_fields)
clearbtn.place(x=340, y=200)

# ---- End GUI ----
r.mainloop()

# Close the connection when done
conn.close()