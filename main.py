from datetime import date, datetime, timedelta
from random import randint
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
    "Red Delicious":147,
    "Golden Delicious":143,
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


def open_quiz():
    quiz_window = Toplevel(root)
    quiz_window.title("Apple Maturity Practice Quiz")
    quiz_window.configure(background="lightblue")
    quiz_window.geometry("600x600")
    quiz_window.minsize(500, 500)
    quiz_window.transient(root)
    quiz_window.grab_set()

    quiz_frame = ttk.Frame(quiz_window, padding=15)
    quiz_frame.pack(fill="both", expand=True)
    ttk.Label(
        quiz_frame,
        text="Practice Quiz",
        justify="center",
        font=("Times New Roman", 30),
    ).pack(pady=(0, 10))
    ttk.Label(
        quiz_frame,
        text="Calculate the maturity date for each variety using this bloom date:",
    ).pack(anchor="w")
    question_output = StringVar()
    ttk.Label(
        quiz_frame, textvariable=question_output, font=("Times New Roman", 20)
    ).pack(anchor="w", pady=(5, 10))

    ttk.Label(quiz_frame, text="Work area").pack(anchor="w")
    work_area = Text(quiz_frame, height=10, wrap="word")
    work_area.pack(fill="both", expand=True, pady=(0, 10))

    ttk.Label(quiz_frame, text="Your maturity dates (MM/DD/YYYY)").pack(anchor="w")
    answer_entries = {}
    for selected_variety in ("Fuji", "Red Delicious", "Golden Delicious"):
        answer_row = ttk.Frame(quiz_frame)
        answer_row.pack(fill="x", pady=(0, 5))
        ttk.Label(answer_row, text=selected_variety, width=20).pack(side=LEFT)
        answer_entry = ttk.Entry(answer_row)
        answer_entry.pack(side=LEFT, fill="x", expand=True)
        answer_entries[selected_variety] = answer_entry
    feedback = StringVar()
    ttk.Label(quiz_frame, textvariable=feedback).pack(anchor="w", pady=(0, 5))

    question = {"bloom_date": None}

    def new_question():
        first_date = date(date.today().year, 4, 1)
        last_date = date(date.today().year, 6, 10)
        date_offset = randint(0, (last_date - first_date).days)
        bloom_date = first_date + timedelta(days=date_offset)
        question["bloom_date"] = bloom_date
        question_output.set(bloom_date.strftime("%B %d, %Y"))
        work_area.delete("1.0", END)
        for answer_entry in answer_entries.values():
            answer_entry.delete(0, END)
        feedback.set("")
        answer_entries["Fuji"].focus_set()

    def check_answer():
        results = []
        for selected_variety, answer_entry in answer_entries.items():
            try:
                answer = datetime.strptime(
                    answer_entry.get().strip(), "%m/%d/%Y"
                ).date()
            except ValueError:
                results.append(f"{selected_variety}: enter a valid date.")
                continue

            correct_answer = calculate_maturity(
                question["bloom_date"], selected_variety
            )
            if answer == correct_answer:
                results.append(f"{selected_variety}: Correct!")
            else:
                results.append(f"{selected_variety}: Not quite — try again.")
        feedback.set("\n".join(results))

    button_frame = ttk.Frame(quiz_frame)
    button_frame.pack(fill="x", pady=(5, 0))
    ttk.Button(button_frame, text="Check Answer", command=check_answer).pack(
        side=LEFT, padx=(0, 5)
    )
    ttk.Button(button_frame, text="Next Question", command=new_question).pack(
        side=LEFT
    )
    ttk.Button(button_frame, text="Close Quiz", command=quiz_window.destroy).pack(
        side=RIGHT
    )
    quiz_window.bind("<Return>", lambda event: check_answer())
    new_question()


ttk.Button(frm, text="Input Date", command=input_date).pack(pady=10)
maturity_date_output = StringVar(value="Not calculated")
ttk.Label(frm, text="Maturity date:").pack(anchor="w")
ttk.Label(frm, textvariable=maturity_date_output).pack(anchor="w")
ttk.Button(frm, text="Practice Quiz", command=open_quiz).pack(pady=10)
ttk.Button(frm, text="Quit", command=root.destroy).pack(side=BOTTOM, anchor=S, pady=10)
root.after(60_000, print_date)
root.mainloop()
