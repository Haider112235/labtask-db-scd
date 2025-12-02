import pyodbc
import tkinter as tk
from tkinter import messagebox

# ---------------- SQL CONNECTION ----------------#
conn = pyodbc.connect(
    'DRIVER={ODBC Driver 17 for SQL Server};'
    'SERVER=NEW-5CD7112ZFC\\SQLEXPRESS;'
    'Trusted_Connection=yes;'
)
cursor = conn.cursor()

cursor.execute("""
IF OBJECT_ID('students', 'U') IS NULL
BEGIN
    CREATE TABLE students(
        id INT IDENTITY(1,1) PRIMARY KEY,
        name NVARCHAR(50),
        age INT,
        grade NVARCHAR(10)
    )
END
""")
conn.commit()

# ---------------- FUNCTIONS ----------------

def add_student():
    name = name_entry.get()
    age = age_entry.get()
    grade = grade_entry.get()

    if name == "" or age == "" or grade == "":
        messagebox.showerror("Error", "All fields are required!")
        return

    cursor.execute("INSERT INTO students (name, age, grade) VALUES (?, ?, ?)", (name, age, grade))
    conn.commit()
    messagebox.showinfo("Success", "Student added successfully")

def update_student():
    student_id = id_entry.get()
    name = name_entry.get()
    age = age_entry.get()
    grade = grade_entry.get()

    if student_id == "":
        messagebox.showerror("Error", "Please enter ID to update!")
        return

    cursor.execute(
        "UPDATE students SET name=?, age=?, grade=? WHERE id=?",
        (name, age, grade, student_id)
    )
    conn.commit()

    if cursor.rowcount == 0:
        messagebox.showerror("Error", "No student found with that ID!")
    else:
        messagebox.showinfo("Updated", "Student updated successfully")

def delete_student():
    student_id = id_entry.get()

    if student_id == "":
        messagebox.showerror("Error", "Enter ID to delete!")
        return

    cursor.execute("DELETE FROM students WHERE id=?", (student_id,))
    conn.commit()

    if cursor.rowcount == 0:
        messagebox.showerror("Error", "No student found with that ID!")
    else:
        messagebox.showinfo("Deleted", "Student deleted successfully")

def show_students():
    cursor.execute("SELECT * FROM students")
    rows = cursor.fetchall()

    win = tk.Toplevel(root)
    win.title("All Students")
    win.geometry("450x300")

    text = tk.Text(win, width=60, height=15)
    text.pack(pady=10)

    text.insert(tk.END, "ID   |   Name           |   Age   | Grade\n")
    text.insert(tk.END, "-"*50 + "\n")

    for r in rows:
        text.insert(tk.END, f"{r.id:<4} | {r.name:<15} | {r.age:<6} | {r.grade}\n")


# ---------------- GUI DESIGN ----------------

root = tk.Tk()
root.title("Students CRUD App (SQL Server)")
root.geometry("400x450")

tk.Label(root, text="Student ID (for Update/Delete)").pack()
id_entry = tk.Entry(root)
id_entry.pack()

tk.Label(root, text="Name").pack()
name_entry = tk.Entry(root)
name_entry.pack()

tk.Label(root, text="Age").pack()
age_entry = tk.Entry(root)
age_entry.pack()

tk.Label(root, text="Grade").pack()
grade_entry = tk.Entry(root)
grade_entry.pack()

tk.Button(root, text="Add Student", width=20, command=add_student).pack(pady=6)
tk.Button(root, text="Update Student (using ID)", width=20, command=update_student).pack(pady=6)
tk.Button(root, text="Delete Student (using ID)", width=20, command=delete_student).pack(pady=6)
tk.Button(root, text="Show Students", width=20, command=show_students).pack(pady=10)

root.mainloop()
