import tkinter as tk
from tkinter import messagebox


def multiply_numbers():
    try:
        num1 = float(entry1.get())
        num2 = float(entry2.get())
        result.set(f"Result: {num1 * num2:g}")
    except ValueError:
        messagebox.showerror("Invalid input", "Please enter valid numbers.")


root = tk.Tk()
root.title("Multiplication Calculator")
root.resizable(False, False)

result = tk.StringVar(value="Result:")

frame = tk.Frame(root, padx=20, pady=20)
frame.pack()

tk.Label(frame, text="First number:").grid(row=0, column=0, sticky="e")
entry1 = tk.Entry(frame, width=15)
entry1.grid(row=0, column=1, padx=(8, 0), pady=5)

tk.Label(frame, text="Second number:").grid(row=1, column=0, sticky="e")
entry2 = tk.Entry(frame, width=15)
entry2.grid(row=1, column=1, padx=(8, 0), pady=5)

tk.Button(frame, text="Multiply", command=multiply_numbers).grid(
    row=2, column=0, columnspan=2, pady=10
)
tk.Label(frame, textvariable=result).grid(row=3, column=0, columnspan=2)

root.mainloop()
