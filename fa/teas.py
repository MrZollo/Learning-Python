import tkinter
from tkinter import *
from tkinter import messagebox
from tkinter import ttk

root = Tk()
root.title("GPA System")
root.geometry("550x500")
root.config(bg="lightblue")
root.resizable(False, False)

Tajuk = Label(root, text="            ~~ The GPA System ~~            ")
Tajuk.place(x=0, y=0)
Tajuk.config(font=("arial", 25), bg=('gray'), fg=("white"))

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

# Labels and Entry Fields
Label(root, text="Matrix Number").place(x=50, y=60)
Label(root, text="Student Name").place(x=50, y=100)
Label(root, text="Diploma").place(x=50, y=140)
Label(root, text="Session").place(x=50, y=180)

Label(root, text="Course").place(x=50, y=215)
Label(root, text="Credit Hour").place(x=200, y=215)
Label(root, text="Grade").place(x=350, y=215)

matrix_number.place(x=200, y=60)
student_name.place(x=200, y=100)
diploma.place(x=200, y=140)
session.place(x=200, y=180)
course1.place(x=50, y=240)
course2.place(x=50, y=270)
course3.place(x=50, y=300)
credit_hour1.place(x=200, y=240)
credit_hour2.place(x=200, y=270)
credit_hour3.place(x=200, y=300)
grade1.place(x=350, y=240)
grade2.place(x=350, y=270)
grade3.place(x=350, y=300)

# GPA Label
gpa_label = Label(root, text="GPA: ")
gpa_label.place(x=50, y=340)

# Buttons
Button(root, text="Display").place(x=50, y=380, width=100, height=30)
Button(root, text="Save").place(x=170, y=380, width=100, height=30)
Button(root, text="Clear").place(x=290, y=380, width=100, height=30)
Button(root, text="Exit").place(x=410, y=380, width=100, height=30)

root.mainloop()