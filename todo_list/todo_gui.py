import tkinter as tk
from tkinter import messagebox

tasks = []

# ---------------- FUNCTIONS ---------------- #

def add_task():
    task = entry.get()
    if task.strip() != "":
        tasks.append(task)
        listbox.insert(tk.END, task)
        entry.delete(0, tk.END)
    else:
        messagebox.showwarning("Warning", "Please enter a task")

def delete_task():
    try:
        selected = listbox.curselection()[0]
        listbox.delete(selected)
        tasks.pop(selected)
    except:
        messagebox.showwarning("Warning", "Select a task")

def update_task():
    try:
        selected = listbox.curselection()[0]
        new_task = entry.get()
        if new_task.strip() != "":
            tasks[selected] = new_task
            listbox.delete(selected)
            listbox.insert(selected, new_task)
            entry.delete(0, tk.END)
        else:
            messagebox.showwarning("Warning", "Enter new task")
    except:
        messagebox.showwarning("Warning", "Select a task")

# Hover effects
def on_enter(e):
    e.widget['background'] = "#555"

def on_leave(e):
    e.widget['background'] = e.widget.default_bg

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("✨ Smart To-Do App")
root.geometry("400x520")
root.configure(bg="#1e1e2f")  # Dark background

# Title
title = tk.Label(root, text="📝 My To-Do List",
                 font=("Segoe UI", 18, "bold"),
                 bg="#1e1e2f", fg="white")
title.pack(pady=15)

# Entry
entry = tk.Entry(root, font=("Segoe UI", 12),
                 bg="#2e2e3e", fg="white",
                 insertbackground="white", width=25)
entry.pack(pady=10, ipady=5)

# Button creator function
def create_button(text, color, command):
    btn = tk.Button(root, text=text,
                    font=("Segoe UI", 11, "bold"),
                    bg=color, fg="white",
                    activebackground="#444",
                    width=15, bd=0,
                    command=command)
    
    btn.default_bg = color
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)
    
    return btn

# Buttons
add_btn = create_button("➕ Add Task", "#28a745", add_task)
add_btn.pack(pady=5)

update_btn = create_button("✏️ Update Task", "#ffc107", update_task)
update_btn.pack(pady=5)

delete_btn = create_button("🗑 Delete Task", "#dc3545", delete_task)
delete_btn.pack(pady=5)

# Listbox Frame
frame = tk.Frame(root, bg="#1e1e2f")
frame.pack(pady=15)

# Listbox
listbox = tk.Listbox(frame,
                     font=("Segoe UI", 11),
                     bg="#2e2e3e", fg="white",
                     selectbackground="#6c63ff",
                     width=30, height=10,
                     bd=0)
listbox.pack(side="left")

# Scrollbar
scrollbar = tk.Scrollbar(frame)
scrollbar.pack(side="right", fill="y")

listbox.config(yscrollcommand=scrollbar.set)
scrollbar.config(command=listbox.yview)

# Footer
footer = tk.Label(root, text="🚀 CodSoft Internship Project",
                  font=("Segoe UI", 9),
                  bg="#1e1e2f", fg="gray")
footer.pack(pady=10)

# Run
root.mainloop()