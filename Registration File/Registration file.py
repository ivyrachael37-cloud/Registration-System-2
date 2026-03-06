import tkinter as tk
from tkinter import ttk, messagebox

students = []

# ---------------- FUNCTIONS ---------------- #

def add_student():
    name = name_var.get()
    phone = phone_var.get()
    residence = residence_var.get()
    course = course_var.get()
    reg = reg_var.get()

    if name == "" or reg == "":
        messagebox.showerror("Error", "Name and Registration Number are required")
        return

    students.append([name, phone, residence, course, reg])
    refresh_table()
    clear_fields()


def update_student():
    selected = table.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a student to update")
        return

    values = table.item(selected, "values")

    for student in students:
        if student[4] == values[4]:
            student[0] = name_var.get()
            student[1] = phone_var.get()
            student[2] = residence_var.get()
            student[3] = course_var.get()
            student[4] = reg_var.get()

    refresh_table()
    clear_fields()


def delete_student():
    selected = table.focus()

    if not selected:
        messagebox.showwarning("Warning", "Select a student to delete")
        return

    values = table.item(selected, "values")

    for student in students:
        if student[4] == values[4]:
            students.remove(student)

    refresh_table()


def select_student(event):
    selected = table.focus()
    values = table.item(selected, "values")

    if values:
        name_var.set(values[0])
        phone_var.set(values[1])
        residence_var.set(values[2])
        course_var.set(values[3])
        reg_var.set(values[4])


def refresh_table():
    for row in table.get_children():
        table.delete(row)

    for student in students:
        table.insert("", tk.END, values=student)


def clear_fields():
    name_var.set("")
    phone_var.set("")
    residence_var.set("")
    course_var.set("")
    reg_var.set("")


def exit_system():
    root.destroy()


# ---------------- GUI ---------------- #

root = tk.Tk()
root.title("Student Registration System")
root.geometry("900x500")
root.configure(bg="#2c3e50")

style = ttk.Style()
style.theme_use("clam")

# Variables
name_var = tk.StringVar()
phone_var = tk.StringVar()
residence_var = tk.StringVar()
course_var = tk.StringVar()
reg_var = tk.StringVar()

# Title
title = tk.Label(root, text="Student Registration System",
                 font=("Arial", 20, "bold"), bg="#2c3e50", fg="white")
title.pack(pady=10)

# Form Frame
form_frame = tk.Frame(root, bg="#34495e")
form_frame.pack(pady=10)

labels = ["Name", "Telephone", "Residence", "Course", "Reg Number"]
variables = [name_var, phone_var, residence_var, course_var, reg_var]

for i in range(len(labels)):
    tk.Label(form_frame, text=labels[i],
             bg="#34495e", fg="white", font=("Arial", 11)).grid(row=i, column=0, padx=10, pady=5)

    tk.Entry(form_frame, textvariable=variables[i],
             font=("Arial", 11), width=30).grid(row=i, column=1, padx=10, pady=5)


# Buttons
button_frame = tk.Frame(root, bg="#2c3e50")
button_frame.pack(pady=10)

tk.Button(button_frame, text="Add Student", width=15, bg="#27ae60", fg="white",
          command=add_student).grid(row=0, column=0, padx=5)

tk.Button(button_frame, text="Update Student", width=15, bg="#2980b9", fg="white",
          command=update_student).grid(row=0, column=1, padx=5)

tk.Button(button_frame, text="Delete Student", width=15, bg="#c0392b", fg="white",
          command=delete_student).grid(row=0, column=2, padx=5)

tk.Button(button_frame, text="Clear", width=15, bg="#7f8c8d", fg="white",
          command=clear_fields).grid(row=0, column=3, padx=5)

tk.Button(button_frame, text="Exit", width=15, bg="#e67e22", fg="white",
          command=exit_system).grid(row=0, column=4, padx=5)


# Table
columns = ("Name", "Phone", "Residence", "Course", "Reg Number")

table = ttk.Treeview(root, columns=columns, show="headings", height=10)

for col in columns:
    table.heading(col, text=col)
    table.column(col, width=150)

table.pack(pady=10)

table.bind("<ButtonRelease-1>", select_student)

root.mainloop()