import tkinter as tk
from tkinter import ttk, messagebox
import mysql.connector

# Grade-to-point mapping
GRADE_POINTS = {
    "A+": 4.00, "A": 4.00, "A-": 3.67,
    "B+": 3.33, "B": 3.00, "B-": 2.67,
    "C+": 2.33, "C": 2.00, "C-": 1.67,
    "D+": 1.33, "D": 1.00, "E": 0.67,
    "F": 0.00
}

# Database initialization
def init_db():
    try:
        with mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="pbt2gpa",
            port=3307
        ) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS gpatable (
                    id INT AUTO_INCREMENT PRIMARY KEY,
                    matrix_number VARCHAR(255),
                    student_name VARCHAR(255),
                    diploma VARCHAR(255),
                    session VARCHAR(255),
                    gpa FLOAT
                )
            """)
            conn.commit()
    except mysql.connector.Error as err:
        messagebox.showerror("Database Error", f"Error initializing database: {err}")

# GPA calculation function
def calculate_gpa(courses):
    total_points = 0
    total_credits = 0
    for course, credit, grade in courses:
        if grade in GRADE_POINTS and credit.isdigit():
            points = GRADE_POINTS[grade] * int(credit)
            total_points += points
            total_credits += int(credit)
    if total_credits == 0:
        return 0
    return round(total_points / total_credits, 2)

# Save data to the database
def save_data():
    if not all([entry_matrix.get(), entry_name.get(), diploma_cb.get(), session_cb.get()]):
        messagebox.showwarning("Warning", "Please complete all personal details.")
        return

    try:
        courses = [
            (course1_cb.get(), credit1_cb.get(), grade1_cb.get()),
            (course2_cb.get(), credit2_cb.get(), grade2_cb.get()),
            (course3_cb.get(), credit3_cb.get(), grade3_cb.get())
        ]
        gpa = calculate_gpa(courses)
        with mysql.connector.connect(
            host="localhost",
            user="root",
            password="",
            database="pbt2gpa",
            port=3307
        ) as conn:
            cursor = conn.cursor()
            cursor.execute("""
                INSERT INTO gpatable (matrix_number, student_name, diploma, session, gpa)
                VALUES (%s, %s, %s, %s, %s)
            """, (entry_matrix.get(), entry_name.get(), diploma_cb.get(), session_cb.get(), gpa))
            conn.commit()

        messagebox.showinfo("Success", f"Data saved successfully!\nMatrix Number: {entry_matrix.get()}\nName: {entry_name.get()}\nGPA: {gpa}")
    except mysql.connector.Error as err:
        messagebox.showerror("Error", f"Failed to save data: {err}")

# Display current input summary
def display_summary():
    if not all([entry_matrix.get(), entry_name.get(), diploma_cb.get(), session_cb.get()]):
        messagebox.showwarning("Warning", "Please complete all personal details.")
        return

    courses = [
        (course1_cb.get(), credit1_cb.get(), grade1_cb.get()),
        (course2_cb.get(), credit2_cb.get(), grade2_cb.get()),
        (course3_cb.get(), credit3_cb.get(), grade3_cb.get())
    ]
    gpa = calculate_gpa(courses)

    top = tk.Toplevel(root)
    top.title("User Input Details")
    top.configure(bg="#cce6ff")

    text = tk.Text(top, width=60, height=18, bg="#e6f2ff")
    text.pack(padx=10, pady=10)

    text.insert(tk.END, f"Matrix Number: {entry_matrix.get()}\n")
    text.insert(tk.END, f"Name: {entry_name.get()}\n")
    text.insert(tk.END, f"Diploma: {diploma_cb.get()}\n")
    text.insert(tk.END, f"Session: {session_cb.get()}\n\n")
    text.insert(tk.END, "Courses Selected:\n")

    for i, (course, credit, grade) in enumerate(courses, 1):
        text.insert(tk.END, f"{i}. {course} | {credit} Credit Hours | Grade: {grade}\n")

    total_credits = sum(int(c[1]) for c in courses if c[1].isdigit())
    text.insert(tk.END, f"\nTotal Credit Hours: {total_credits}\n")
    text.insert(tk.END, f"GPA: {gpa}\n")

    tk.Button(top, text="Close", command=top.destroy, bg="#6699ff", fg="white").pack(pady=5)

# Clear all inputs
def clear_inputs():
    entry_matrix.delete(0, tk.END)
    entry_name.delete(0, tk.END)
    for cb in [diploma_cb, session_cb,
               course1_cb, credit1_cb, grade1_cb,
               course2_cb, credit2_cb, grade2_cb,
               course3_cb, credit3_cb, grade3_cb]:
        cb.set("")

# Exit application
def exit_app():
    if messagebox.askyesno("Alert", "Do you want to exit this program?"):
        root.destroy()

# ================= GUI Setup =================
root = tk.Tk()
root.title("The GPA System")
root.geometry("650x550")
root.resizable(False, False)
root.configure(bg="#cce6ff")  # Light blue background

# Title Label
title_label = tk.Label(root, text="The GPA System", font=("Arial", 24, "bold"), bg="#cce6ff", fg="#003366")
title_label.pack(pady=10)

# Frames
personal_frame = tk.LabelFrame(root, text="Personal Information", padx=10, pady=10, bg="#e6f2ff")
personal_frame.pack(fill="x", padx=20, pady=10)

course_frame = tk.LabelFrame(root, text="Course Details", padx=10, pady=10, bg="#e6f2ff")
course_frame.pack(fill="x", padx=20, pady=10)

button_frame = tk.Frame(root, bg="#cce6ff")
button_frame.pack(pady=20)

# Personal Info Inputs
tk.Label(personal_frame, text="Matrix Number:", bg="#e6f2ff").grid(row=0, column=0, sticky='w', pady=2)
entry_matrix = tk.Entry(personal_frame)
entry_matrix.grid(row=0, column=1, pady=2)

tk.Label(personal_frame, text="Name:", bg="#e6f2ff").grid(row=1, column=0, sticky='w', pady=2)
entry_name = tk.Entry(personal_frame)
entry_name.grid(row=1, column=1, pady=2)

tk.Label(personal_frame, text="Diploma:", bg="#e6f2ff").grid(row=2, column=0, sticky='w', pady=2)
diploma_cb = ttk.Combobox(personal_frame, values=["DDT", "DEP", "DCS"])
diploma_cb.grid(row=2, column=1, pady=2)

tk.Label(personal_frame, text="Session:", bg="#e6f2ff").grid(row=3, column=0, sticky='w', pady=2)
session_cb = ttk.Combobox(personal_frame, values=["Session I 2024/2025", "Session II 2024/2025"])
session_cb.grid(row=3, column=1, pady=2)

# Course Details Inputs
tk.Label(course_frame, text="Course Code", bg="#e6f2ff").grid(row=0, column=0, padx=5)
tk.Label(course_frame, text="Credit Hour", bg="#e6f2ff").grid(row=0, column=1, padx=5)
tk.Label(course_frame, text="Grade", bg="#e6f2ff").grid(row=0, column=2, padx=5)

course1_cb = ttk.Combobox(course_frame, values=["P40203", "T40163", "S40212"])
credit1_cb = ttk.Combobox(course_frame, values=["2", "3", "4"])
grade1_cb = ttk.Combobox(course_frame, values=list(GRADE_POINTS.keys()))
course1_cb.grid(row=1, column=0, pady=2)
credit1_cb.grid(row=1, column=1, pady=2)
grade1_cb.grid(row=1, column=2, pady=2)

course2_cb = ttk.Combobox(course_frame, values=["P40203", "T40163", "S40212"])
credit2_cb = ttk.Combobox(course_frame, values=["2", "3", "4"])
grade2_cb = ttk.Combobox(course_frame, values=list(GRADE_POINTS.keys()))
course2_cb.grid(row=2, column=0, pady=2)
credit2_cb.grid(row=2, column=1, pady=2)
grade2_cb.grid(row=2, column=2, pady=2)

course3_cb = ttk.Combobox(course_frame, values=["P40203", "T40163", "S40212"])
credit3_cb = ttk.Combobox(course_frame, values=["2", "3", "4"])
grade3_cb = ttk.Combobox(course_frame, values=list(GRADE_POINTS.keys()))
course3_cb.grid(row=3, column=0, pady=2)
credit3_cb.grid(row=3, column=1, pady=2)
grade3_cb.grid(row=3, column=2, pady=2)

# Buttons
tk.Button(button_frame, text="Display", width=12, command=display_summary, bg="#6699ff", fg="white").grid(row=0, column=0, padx=5)
tk.Button(button_frame, text="Save", width=12, command=save_data, bg="#6699ff", fg="white").grid(row=0, column=1, padx=5)
tk.Button(button_frame, text="Clear", width=12, command=clear_inputs, bg="#6699ff", fg="white").grid(row=0, column=2, padx=5)
tk.Button(button_frame, text="Exit", width=12, command=exit_app, bg="#6699ff", fg="white").grid(row=0, column=3, padx=5)

# Initialize Database
init_db()

# Run the app
root.mainloop()