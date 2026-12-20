import tkinter as tk
from tkinter import messagebox
from datetime import date


def calculate_age():
	try:
		birth_day = int(day_entry.get())
		birth_month = int(month_entry.get())
		birth_year = int(year_entry.get())
		birth_date = date(birth_year, birth_month, birth_day)
		today = date.today()

		if birth_date > today:
			messagebox.showerror("Invalid date", "Birth date cannot be in the future.")
			return

		age = today.year - birth_date.year
		if (today.month, today.day) < (birth_date.month, birth_date.day):
			age -= 1

		result_label.config(text=f"Your present age is {age} years.")
	except ValueError:
		messagebox.showerror(
			"Invalid input",
			"Enter a valid day, month, and year (for example: 15, 8, 2000).",
		)


root = tk.Tk()
root.title("Age Calculator")
root.resizable(False, False)

tk.Label(root, text="Enter your birth date", font=("Arial", 16, "bold")).grid(
	row=0, column=0, columnspan=2, padx=20, pady=(18, 12)
)

tk.Label(root, text="Day:").grid(row=1, column=0, sticky="e", padx=8, pady=5)
day_entry = tk.Entry(root, width=18)
day_entry.grid(row=1, column=1, padx=8, pady=5)

tk.Label(root, text="Month:").grid(row=2, column=0, sticky="e", padx=8, pady=5)
month_entry = tk.Entry(root, width=18)
month_entry.grid(row=2, column=1, padx=8, pady=5)

tk.Label(root, text="Year:").grid(row=3, column=0, sticky="e", padx=8, pady=5)
year_entry = tk.Entry(root, width=18)
year_entry.grid(row=3, column=1, padx=8, pady=5)

tk.Button(root, text="Calculate Age", command=calculate_age).grid(
	row=4, column=0, columnspan=2, pady=12
)
result_label = tk.Label(root, text="", font=("Arial", 12))
result_label.grid(row=5, column=0, columnspan=2, padx=15, pady=(0, 18))

root.mainloop()
