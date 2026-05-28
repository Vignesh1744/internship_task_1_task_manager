from tkinter import *
from tkinter import ttk
from tkinter import messagebox
from tkcalendar import DateEntry
import json
from datetime import datetime

# ================= WINDOW =================

root = Tk()

root.title("Smart Task Manager")
root.geometry("1100x700")
root.configure(bg="#1e1e1e")

# ================= FILE =================

TASK_FILE = "tasks.json"

# ================= FUNCTIONS =================

def save_tasks():

    tasks = []

    for item in tree.get_children():

        values = tree.item(item)["values"]

        task_data = {
            "task": values[0],
            "category": values[1],
            "priority": values[2],
            "deadline": values[3],
            "created": values[4]
        }

        tasks.append(task_data)

    with open(TASK_FILE, "w") as file:
        json.dump(tasks, file, indent=4)

    messagebox.showinfo("Saved", "Tasks saved successfully")


def load_tasks():

    try:

        with open(TASK_FILE, "r") as file:

            tasks = json.load(file)

            for task in tasks:

                tree.insert(
                    "",
                    END,
                    values=(
                        task["task"],
                        task["category"],
                        task["priority"],
                        task["deadline"],
                        task["created"]
                    )
                )

    except:
        pass


def add_task():

    task = task_entry.get()
    category = category_entry.get()
    priority = priority_box.get()
    deadline = deadline_entry.get()

    created_time = datetime.now().strftime("%d-%m-%Y %H:%M")

    if task == "" or category == "" or priority == "":
        messagebox.showerror("Error", "Please fill all fields")
        return

    tree.insert(
        "",
        END,
        values=(
            task,
            category,
            priority,
            deadline,
            created_time
        )
    )

    task_entry.delete(0, END)
    category_entry.delete(0, END)
    priority_box.set("")


def delete_task():

    selected_item = tree.selection()

    if not selected_item:
        messagebox.showwarning("Warning", "Select a task to delete")
        return

    for item in selected_item:
        tree.delete(item)


def recommend_priority():

    task = task_entry.get().lower()

    high_priority_words = [
        "exam",
        "project",
        "assignment",
        "submission",
        "interview",
        "deadline"
    ]

    medium_priority_words = [
        "meeting",
        "study",
        "practice",
        "revision"
    ]

    if any(word in task for word in high_priority_words):
        priority_box.set("High")

    elif any(word in task for word in medium_priority_words):
        priority_box.set("Medium")

    else:
        priority_box.set("Low")


def search_task():

    search_text = search_entry.get().lower()

    for item in tree.get_children():

        values = tree.item(item)["values"]

        task_name = str(values[0]).lower()

        if search_text in task_name:
            tree.selection_set(item)
            tree.focus(item)


# ================= TITLE =================

title = Label(
    root,
    text="Smart Task Manager",
    font=("Arial", 26, "bold"),
    bg="#1e1e1e",
    fg="white"
)

title.pack(pady=20)

# ================= INPUT FRAME =================

input_frame = Frame(root, bg="#1e1e1e")
input_frame.pack(pady=10)

# Task Name
Label(
    input_frame,
    text="Task Name",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10, pady=10)

task_entry = Entry(
    input_frame,
    width=30,
    font=("Arial", 12)
)

task_entry.grid(row=0, column=1)

# Category
Label(
    input_frame,
    text="Category",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
).grid(row=1, column=0, padx=10, pady=10)

category_entry = Entry(
    input_frame,
    width=30,
    font=("Arial", 12)
)

category_entry.grid(row=1, column=1)

# Priority
Label(
    input_frame,
    text="Priority",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
).grid(row=2, column=0, padx=10, pady=10)

priority_box = ttk.Combobox(
    input_frame,
    values=["High", "Medium", "Low"],
    width=27,
    font=("Arial", 12)
)

priority_box.grid(row=2, column=1)

# Deadline
Label(
    input_frame,
    text="Deadline",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
).grid(row=3, column=0, padx=10, pady=10)

deadline_entry = DateEntry(
    input_frame,
    width=27,
    font=("Arial", 12),
    background="darkblue",
    foreground="white",
    borderwidth=2
)

deadline_entry.grid(row=3, column=1)

# ================= BUTTONS =================

button_frame = Frame(root, bg="#1e1e1e")
button_frame.pack(pady=20)

Button(
    button_frame,
    text="Add Task",
    command=add_task,
    bg="#4CAF50",
    fg="white",
    width=18,
    font=("Arial", 11, "bold")
).grid(row=0, column=0, padx=10)

Button(
    button_frame,
    text="Delete Task",
    command=delete_task,
    bg="#f44336",
    fg="white",
    width=18,
    font=("Arial", 11, "bold")
).grid(row=0, column=1, padx=10)

Button(
    button_frame,
    text="Recommend Priority",
    command=recommend_priority,
    bg="#2196F3",
    fg="white",
    width=18,
    font=("Arial", 11, "bold")
).grid(row=0, column=2, padx=10)

Button(
    button_frame,
    text="Save Tasks",
    command=save_tasks,
    bg="#9C27B0",
    fg="white",
    width=18,
    font=("Arial", 11, "bold")
).grid(row=0, column=3, padx=10)

# ================= SEARCH =================

search_frame = Frame(root, bg="#1e1e1e")
search_frame.pack(pady=10)

Label(
    search_frame,
    text="Search Task:",
    bg="#1e1e1e",
    fg="white",
    font=("Arial", 12)
).grid(row=0, column=0, padx=10)

search_entry = Entry(
    search_frame,
    width=30,
    font=("Arial", 12)
)

search_entry.grid(row=0, column=1, padx=10)

Button(
    search_frame,
    text="Search",
    command=search_task,
    bg="#FF9800",
    fg="white",
    width=15,
    font=("Arial", 11, "bold")
).grid(row=0, column=2)

# ================= TABLE =================

table_frame = Frame(root)
table_frame.pack(pady=20)

columns = (
    "Task",
    "Category",
    "Priority",
    "Deadline",
    "Created Time"
)

tree = ttk.Treeview(
    table_frame,
    columns=columns,
    show="headings",
    height=15
)

# Headings
for col in columns:
    tree.heading(col, text=col)

# Column Widths
tree.column("Task", width=250)
tree.column("Category", width=150)
tree.column("Priority", width=100)
tree.column("Deadline", width=120)
tree.column("Created Time", width=180)

tree.pack()

# ================= LOAD SAVED TASKS =================

load_tasks()

# ================= RUN =================

root.mainloop()