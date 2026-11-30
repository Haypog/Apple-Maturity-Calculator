import math
from tkinter import *

from tkinter import ttk

Red_Delicious = 147
Golden_Delicious = 143
Fuji = 165


root = Tk()
frm = ttk.Frame(root, padding=10)
frm.pack()
root.title("Apple Maturity Calculator")

ttk.Label(frm, text="Apple Maturity Calculator", justify="center", font=("Times New Roman", 50)).pack(padx=50)
ttk.Button(frm, text="Quit", command=root.destroy).pack(anchor=S,padx=50, pady=300)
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

month_dropdown = ttk.Combobox(
    frm,
    values=list(month_days.keys()),
    state="readonly",
)
month_dropdown.pack()

# When you need the number of days:
days = month_days[month_dropdown.get()]
root.mainloop()

