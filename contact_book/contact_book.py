import tkinter as tk
from tkinter import messagebox
import re

contacts = []

# ---------------- VALIDATION ---------------- #

def is_valid_phone(phone):
    return phone.isdigit() and len(phone) == 10

def is_valid_email(email):
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    return re.match(pattern, email)

# ---------------- FUNCTIONS ---------------- #

def add_contact():
    contact = {
        "name": name_entry.get(),
        "phone": phone_entry.get(),
        "email": email_entry.get(),
        "address": address_entry.get(),
        "notes": notes_entry.get("1.0", tk.END).strip()
    }

    # Validation
    if not contact["name"] or not contact["phone"]:
        messagebox.showwarning("Error", "Name & Phone required")
        return

    if not is_valid_phone(contact["phone"]):
        messagebox.showerror("Error", "Phone must be exactly 10 digits")
        return

    if contact["email"] and not is_valid_email(contact["email"]):
        messagebox.showerror("Error", "Invalid email format")
        return

    contacts.append(contact)
    display_contacts()
    clear_fields()

def delete_contact(index):
    contacts.pop(index)
    display_contacts()

def update_contact(index):
    contact = contacts[index]

    name_entry.delete(0, tk.END)
    name_entry.insert(0, contact["name"])

    phone_entry.delete(0, tk.END)
    phone_entry.insert(0, contact["phone"])

    email_entry.delete(0, tk.END)
    email_entry.insert(0, contact["email"])

    address_entry.delete(0, tk.END)
    address_entry.insert(0, contact["address"])

    notes_entry.delete("1.0", tk.END)
    notes_entry.insert(tk.END, contact["notes"])

    contacts.pop(index)
    display_contacts()

def search_contact():
    query = search_entry.get().lower()
    filtered = [c for c in contacts if query in c["name"].lower() or query in c["phone"]]
    display_contacts(filtered)

def clear_fields():
    name_entry.delete(0, tk.END)
    phone_entry.delete(0, tk.END)
    email_entry.delete(0, tk.END)
    address_entry.delete(0, tk.END)
    notes_entry.delete("1.0", tk.END)

# ---------------- DISPLAY ---------------- #

def display_contacts(data=None):
    for widget in card_frame.winfo_children():
        widget.destroy()

    data = data if data else contacts

    for i, contact in enumerate(data):
        card = tk.Frame(card_frame, bg="#ffffff", bd=1, relief="solid")
        card.pack(pady=8, padx=10, fill="x")

        tk.Label(card, text=contact["name"],
                 font=("Segoe UI", 16, "bold"),
                 bg="#ffffff").pack(anchor="w")

        tk.Label(card, text=f"📞 {contact['phone']}  |  📧 {contact['email']}",
                 font=("Segoe UI", 11),
                 bg="#ffffff").pack(anchor="w")

        tk.Label(card, text=f"📍 {contact['address']}",
                 font=("Segoe UI", 11),
                 bg="#ffffff").pack(anchor="w")

        tk.Label(card, text=f"📝 {contact['notes']}",
                 font=("Segoe UI", 10),
                 bg="#ffffff", fg="gray").pack(anchor="w")

        btn_frame = tk.Frame(card, bg="#ffffff")
        btn_frame.pack(anchor="e", pady=5)

        tk.Button(btn_frame, text="Edit",
                  bg="#ffc107", fg="black",
                  font=("Segoe UI", 10, "bold"),
                  command=lambda i=i: update_contact(i)).pack(side="left", padx=5)

        tk.Button(btn_frame, text="Delete",
                  bg="#dc3545", fg="white",
                  font=("Segoe UI", 10, "bold"),
                  command=lambda i=i: delete_contact(i)).pack(side="left")

# ---------------- UI ---------------- #

root = tk.Tk()
root.title("📒 Contact Manager")
root.geometry("550x700")
root.configure(bg="#f5f5f5")  # Light theme

# Title
tk.Label(root, text="📒 Contact Book",
         font=("Segoe UI", 20, "bold"),
         bg="#f5f5f5").pack(pady=10)

# Input Frame
input_frame = tk.Frame(root, bg="#f5f5f5")
input_frame.pack(pady=10)

def create_entry(label, row):
    tk.Label(input_frame, text=label,
             font=("Segoe UI", 12),
             bg="#f5f5f5").grid(row=row, column=0, padx=5, pady=5)

    entry = tk.Entry(input_frame, width=25,
                     font=("Segoe UI", 12),
                     bg="white")
    entry.grid(row=row, column=1, padx=5, pady=5)
    return entry

name_entry = create_entry("Name", 0)
phone_entry = create_entry("Phone", 1)
email_entry = create_entry("Email", 2)
address_entry = create_entry("Address", 3)

# Notes
tk.Label(input_frame, text="Notes",
         font=("Segoe UI", 12),
         bg="#f5f5f5").grid(row=4, column=0)

notes_entry = tk.Text(input_frame, height=3, width=25,
                      font=("Segoe UI", 11),
                      bg="white")
notes_entry.grid(row=4, column=1)

# Button
tk.Button(root, text="Add Contact",
          bg="#28a745", fg="white",
          font=("Segoe UI", 12, "bold"),
          width=18,
          command=add_contact).pack(pady=10)

# Search
search_entry = tk.Entry(root, width=30,
                        font=("Segoe UI", 12))
search_entry.pack(pady=5)

tk.Button(root, text="Search",
          bg="#17a2b8", fg="white",
          font=("Segoe UI", 11, "bold"),
          command=search_contact).pack()

# Card Frame
card_frame = tk.Frame(root, bg="#f5f5f5")
card_frame.pack(fill="both", expand=True)

# Run
root.mainloop()