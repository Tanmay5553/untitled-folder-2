import tkinter as tk
import math


def convert_to_centimeters():
	try:
		inches = float(inches_entry.get())
		centimeters = inches * 2.54
		result_label.config(text=f"{inches:g} inches = {centimeters:.2f} centimeters")
	except ValueError:
		result_label.config(text="Please enter a valid number.")


window = tk.Tk()
window.title("Inches to Centimeters")
window.resizable(False, False)

tk.Label(window, text="Enter length in inches:").pack(padx=16, pady=(16, 4))
inches_entry = tk.Entry(window)
inches_entry.pack(padx=16, pady=4)
inches_entry.focus()

tk.Button(window, text="Convert", command=convert_to_centimeters).pack(pady=8)
result_label = tk.Label(window, text="")
result_label.pack(padx=16, pady=(0, 16))

window.mainloop()
