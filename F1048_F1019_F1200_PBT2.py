import mysql.connector
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

# Database connection
conn = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="pbt2gpa"
)

cursor = conn.cursor()

cursor.execute('''CREATE TABLE IF NOT EXISTS gpatable (
                id INT(11) NOT NULL AUTO_INCREMENT,
                matrix_number VARCHAR(12),
                student_name VARCHAR(255),
                diploma VARCHAR(50),
                session VARCHAR(50),
                gpa FLOAT,
                PRIMARY KEY (id));''')

conn.commit()

# Function to clear all input fields
def clear_fields():
    matrix_number.delete(0, END)
    student_name.delete(0, END)
    diploma.set('')
    session.set('')
    course1.set('')
    course2.set('')
    course3.set('')
    credit_hour1.set('')
    credit_hour2.set('')
    credit_hour3.set('')
    grade1.set('')
    grade2.set('')
    grade3.set('')
    gpa_label.config(text="GPA: ")

# Function to calculate GPA
def calculate_gpa():
    try:
        grade_points = {
            'A+': 4.00, 'A': 4.00, 'A-': 3.67,
            'B+': 3.33, 'B': 3.00, 'B-': 2.67,
            'C+': 2.33, 'C': 2.00, 'C-': 1.67,
            'D+': 1.33, 'D': 1.00, 'E': 0.67,
            'E-': 0.33, 'F': 0.00
        }

        grades = [grade1.get(), grade2.get(), grade3.get()]
        credit_hours = [int(credit_hour1.get()), int(credit_hour2.get()), int(credit_hour3.get())]

        points1 = grade_points[grade1.get()] * credit_hour1.get()
        points2 = grade_points[grade2.get()] * credit_hour2.get()
        points3 = grade_points[grade3.get()] * credit_hour3.get()
        
        total_points = points1 + points2 + points3
        
        total_credits = sum(credit_hours)
        
        gpa = total_points / total_credits if total_credits > 0 else 0
        gpa_label.config(text=f"GPA: {gpa:.2f}")
        return gpa
    except Exception as e:
        messagebox.showerror("Error", "Invalid input. Check grades and credit hours.")
        return None
    

# Function to display user input details
from tkinter import Toplevel, Label, Frame, Button, LEFT

def display_details():
    try:
        matrix_val = matrix_number.get()
        name_val = student_name.get()
        diploma_val = diploma.get()
        session_val = session.get()
        gpa_val = calculate_gpa()

        courses = [
            (course1.get(), credit_hour1.get(), grade1.get()),
            (course2.get(), credit_hour2.get(), grade2.get()),
            (course3.get(), credit_hour3.get(), grade3.get())
        ]
        
        if not matrix_val or not name_val or not diploma_val or not session_val or not gpa_val:
            messagebox.showerror("Error", "Please fill in all fields.")
            return

        # Create a new Toplevel window
        details_window = Toplevel(root)
        details_window.title("User Input Details")
        details_window.geometry("450x350")
        details_window.configure(bg="white")  # Set background color

        # Create a frame inside the window
        frame = Frame(details_window, padx=15, pady=15, relief="solid", borderwidth=2, bg="white")
        frame.pack(padx=10, pady=10, fill="both", expand=True)

        # Display user details inside the frame
        text = f"""Matrix Number: {matrix_val}\nName: {name_val}\nDiploma: {diploma_val}\nSession: {session_val}\nCourses Selected:"""
        total_credit_hours = 0
        for i, (course, credit, grade) in enumerate(courses, start=1):
            if course and credit and grade:
                text += f"{i}. {course} | {credit} Credit Hours | Grade: {grade}\n"
                total_credit_hours += int(credit)

        text += f"\nTotal Credit Hours: {total_credit_hours}\nGPA: {gpa_val:.2f}"

        label = Label(frame, text=text, justify=LEFT, anchor="w", padx=10, pady=10, bg="white")
        label.pack()

        close_button = Button(details_window, text="Close", command=details_window.destroy)
        close_button.pack(pady=5)

    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to add a new entry
def add_entry():
    try:
        matrix_val = matrix_number.get()
        name_val = student_name.get()
        diploma_val = diploma.get()
        session_val = session.get()
        gpa_val = calculate_gpa()

        if not matrix_val or not name_val or not diploma_val or not session_val or not gpa_val:
            messagebox.showerror("Error", "Please fill in all fields correctly.")
            return
        else:
            sql = "INSERT INTO gpatable (matrix_number, student_name, diploma, session, gpa) VALUES (%s, %s, %s, %s, %s)"
            val = (matrix_val, name_val, diploma_val, session_val, gpa_val)
            cursor.execute(sql, val)
            conn.commit()
            
            messagebox.showinfo("Success", f"Data saved successfully!\n\nMatrix Number: {matrix_val}\nName: {name_val}\nDiploma: {diploma_val}\nSession: {session_val}\nGPA: {gpa_val:.2f}")
            clear_fields()
    except Exception as e:
        messagebox.showerror("Error", str(e))

# Function to exit the application
def exit_app():
    if messagebox.askokcancel("Exit", "Are you sure you want to exit?"):
        root.destroy()

# GUI Setup
root = Tk()
root.title("GPA System")
root.geometry("850x560")

Tajuk = Label(root, text="                            ~~ The GPA System ~~                             ")
Tajuk.place(x=0, y=10)
Tajuk.config(font=("arial", 25), bg=('black'), fg=("white"))

# Labels and Entry Fields
Label(root, text="Matrix Number").place(x=40, y=60)
Label(root, text="Student Name").place(x=40, y=100)
Label(root, text="Diploma").place(x=40, y=140)
Label(root, text="Session").place(x=40, y=180)

Label(root, text="Course").place(x=200, y=220)
Label(root, text="Credit Hour").place(x=400, y=220)
Label(root, text="Grade").place(x=600, y=220)

matrix_number = Entry(root)
student_name = Entry(root)
diploma = ttk.Combobox(root, values=["DDT", "DIT", "DMT"])
session = ttk.Combobox(root, values=["Session I 2024/2025", "Session II 2024/2025"])
course1 = ttk.Combobox(root, values=["P 40203", "T 40163", "S 40212"])
course2 = ttk.Combobox(root, values=["P 40203", "T 40163", "S 40212"])
course3 = ttk.Combobox(root, values=["P 40203", "T 40163", "S 40212"])
credit_hour1 = ttk.Combobox(root, values=["1", "2", "3", "4"])
credit_hour2 = ttk.Combobox(root, values=["1", "2", "3", "4"])
credit_hour3 = ttk.Combobox(root, values=["1", "2", "3", "4"])
grade1 = ttk.Combobox(root, values=["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "E", "E-", "F"])
grade2 = ttk.Combobox(root, values=["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "E", "E-", "F"])
grade3 = ttk.Combobox(root, values=["A+", "A", "A-", "B+", "B", "B-", "C+", "C", "C-", "D+", "D", "E", "E-", "F"])

matrix_number.place(x=200, y=60)
student_name.place(x=200, y=100)
diploma.place(x=200, y=140)
session.place(x=200, y=180)
course1.place(x=200, y=240)
course2.place(x=200, y=270)
course3.place(x=200, y=300)
credit_hour1.place(x=400, y=240)
credit_hour2.place(x=400, y=270)
credit_hour3.place(x=400, y=300)
grade1.place(x=600, y=240)
grade2.place(x=600, y=270)
grade3.place(x=600, y=300)

# GPA Label
gpa_label = Label(root, text="GPA: ")
gpa_label.place(x=200, y=340)

# Buttons
Button(root, text="Display", command=display_details).place(x=195, y=380, width=100, height=30)
Button(root, text="Save", command=add_entry).place(x=310, y=380, width=100, height=30)
Button(root, text="Clear", command=clear_fields).place(x=425, y=380, width=100, height=30)
Button(root, text="Exit", command=exit_app).place(x=540, y=380, width=100, height=30)

root.mainloop()


