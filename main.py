import math
from tkinter import *
from tkinter import messagebox

from tkinter import ttk

Red_Delicious = 147
Golden_Delicious = 143
Fuji = 165


root = Tk()
frm = ttk.Frame(root, padding=10)
frm.pack(fill="both", expand=True)
root.title("Apple Maturity Calculator")

ttk.Label(frm, text="Apple Maturity Calculator", justify="center", font=("Times New Roman", 50)).pack(padx=50)
root.minsize(500,500)


month_days = {
    "April": 30,
    "May": 31,
    "June": 30,
    "July": 31,
    "August": 31,
    "September": 30,
    "October": 31,
    "November": 30,
}

ttk.Label(frm, text="Month").pack(anchor="w")
month_dropdown = ttk.Combobox(
    frm,
    values=list(month_days.keys()),
    state="readonly",
)
month_dropdown.pack(fill="x")

ttk.Label(frm, text="Day of the month").pack(anchor="w", pady=(10, 0))
day_entry = ttk.Entry(frm)
day_entry.pack(fill="x")


def input_date():
    month = month_dropdown.get()
    try:
        day = int(day_entry.get())
    except ValueError:
        messagebox.showerror("Invalid date", "Enter a numeric day of the month.")
        return

    if month not in month_days or not 1 <= day <= month_days[month]:
        messagebox.showerror("Invalid date", "Choose a month and enter a valid day.")
        return

    messagebox.showinfo("Date entered", f"{month} {day}")


ttk.Button(frm, text="Input Date", command=input_date).pack(pady=10)
maturity_date_output = StringVar(value="Not calculated")
ttk.Label(frm, text="Maturity date:").pack(anchor="w")
ttk.Label(frm, textvariable=maturity_date_output).pack(anchor="w")
ttk.Button(frm, text="Quit", command=root.destroy).pack(side=BOTTOM, anchor=S, pady=10)
root.mainloop()

