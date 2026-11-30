import math
from tkinter import *

from tkinter import ttk

Red_Delicious = 147
Golden_Delicious = 143
Fuji = 165

April = 30
May = 31
june = 30
july = 31
august = 31
september = 30
october = 31
novemeber = 30

root = Tk()
frm = ttk.Frame(root, padding=10)
frm.grid()
root.title("Apple Maturity Calculator")
ttk.Label(frm, text="Apple Maturity Calculator").grid(column=0, row=0)
ttk.Button(frm, text="Quit", command=root.destroy).grid(column=1, row=0)
root.minsize(320,240)
root.mainloop()

