from datetime import date, timedelta
from tkinter import *
from tkinter import messagebox
from tkinter import ttk
import math

month = None
day = None
variety = None
root = Tk()
root.configure(background="lightblue")
style = ttk.Style(root)
style.configure("TFrame", background="lightblue")
style.configure("TLabel", background="lightblue")
frm = ttk.Frame(root, padding=10)
frm.pack(fill="both", expand=True)
root.title("Apple Maturity Calculator")

ttk.Label(frm, text="Apple Maturity Calculator", justify="center", font=("Times New Roman", 50)).pack(padx=50)
ttk.Label(frm, text="Please note that this is an estimation.", justify="center", font=("Times New Roman", 20)).pack(padx=50)
root.minsize(500,500)

varieties = {
    "Red Delicious":143,
    "Golden Delicious":147,
    "Fuji":165,
    "Gala":140,
    "McIntosh":125,
    "Honeycrisp":160,

}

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
month_numbers = {
    "January": 1,
    "February": 2,
    "March": 3,
    "April": 4,
    "May": 5,
    "June": 6,
    "July": 7,
    "August": 8,
    "September": 9,
    "October": 10,
    "November": 11,
    "December": 12,
}
ttk.Label(frm, text="Variety").pack(anchor="w")
variety_dropdown = ttk.Combobox(
    frm,
    values=list(varieties.keys()),
    state="readonly",
)
variety_dropdown.pack(fill="x")
ttk.Label(frm, text="Month of bloom").pack(anchor="w")
month_dropdown = ttk.Combobox(
    frm,
    values=list(month_days.keys()),
    state="readonly",
)
month_dropdown.pack(fill="x")

ttk.Label(frm, text="Day of the month (Bloom Date)").pack(anchor="w", pady=(10, 0))
day_entry = ttk.Entry(frm)
day_entry.pack(fill="x")
ttk.Label(frm, text="Year of bloom").pack(anchor="w", pady=(10, 0))
year_entry = ttk.Entry(frm)
year_entry.pack(fill="x")

def input_date():
    global month, day, variety
    selected_month = month_dropdown.get()
    selected_variety = variety_dropdown.get()
    try:
        selected_day = int(day_entry.get())
        selected_year = int(year_entry.get())
        bloom_date = date(selected_year, month_numbers[selected_month], selected_day)
    except (ValueError, KeyError):
        messagebox.showerror("Invalid date", "Enter a valid bloom month, day, and year.")
        return

    if selected_variety not in varieties:
        messagebox.showerror("Invalid variety", "Choose an apple variety.")
        return

    month = selected_month
    day = selected_day
    variety = selected_variety
    maturity_date = calculate_maturity(bloom_date, variety)
    maturity_date_output.set(maturity_date.strftime("%B %d, %Y"))


def print_date():
    if month is not None:
        print(month,day, variety)
    root.after(60_000, print_date)

def calculate_maturity(bloom_date, variety):
    return bloom_date + timedelta(days=varieties[variety])

ttk.Button(frm, text="Input Date", command=input_date).pack(pady=10)
maturity_date_output = StringVar(value="Not calculated")
ttk.Label(frm, text="Maturity date:").pack(anchor="w")
ttk.Label(frm, textvariable=maturity_date_output).pack(anchor="w")
ttk.Button(frm, text="Quit", command=root.destroy).pack(side=BOTTOM, anchor=S, pady=10)
root.after(60_000, print_date)
root.mainloop()
