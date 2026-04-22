import tkinter as tk

# Function
def calculate():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        op = operation.get()

        if op == "+":
            result = num1 + num2
        elif op == "-":
            result = num1 - num2
        elif op == "*":
            result = num1 * num2
        elif op == "/":
            if num2 != 0:
                result = num1 / num2
            else:
                result = "Error: Divide by zero"
        else:
            result = "Invalid"

        result_label.config(text=f"Result: {result}")

    except:
        result_label.config(text="Invalid Input!")


# Window
root = tk.Tk()
root.title("Calculator")
root.geometry("450x450")
root.configure(bg="#f2f2f2")

# Title
tk.Label(root, text="Calculator", font=("Arial", 20, "bold"), bg="#f2f2f2").pack(pady=15)

# Entry fields
entry1 = tk.Entry(root, font=("Arial", 14), justify="center")
entry1.pack(pady=5)

entry2 = tk.Entry(root, font=("Arial", 14), justify="center")
entry2.pack(pady=5)

# Operation Label
tk.Label(root, text="Select Operation", font=("Arial", 12), bg="#f2f2f2").pack(pady=10)

# Operation Frame (FIXED)
operation = tk.StringVar()
operation.set("+")

op_frame = tk.Frame(root, bg="#f2f2f2")
op_frame.pack()

# 2x2 Grid buttons
ops = ["+", "-", "*", "/"]

row = 0
col = 0

for op in ops:
    tk.Radiobutton(
        op_frame,
        text=op,
        variable=operation,
        value=op,
        font=("Arial", 14, "bold"),
        width=5,
        indicatoron=0,   # makes it look like button 😎
        bg="#ffffff",
        selectcolor="#4CAF50"
    ).grid(row=row, column=col, padx=10, pady=10)

    col += 1
    if col > 1:
        col = 0
        row += 1

# Calculate Button
tk.Button(
    root,
    text="Calculate",
    command=calculate,
    font=("Arial", 14, "bold"),
    bg="#4CAF50",
    fg="white",
    width=15
).pack(pady=20)

# Result
result_label = tk.Label(root, text="Result: ", font=("Arial", 14), bg="#f2f2f2")
result_label.pack(pady=10)

# Run
root.mainloop()