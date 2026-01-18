import tkinter as tk
from datetime import datetime
def calculate_age():
    day = int(day_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())
    today = datetime.now()
    age = today.year - year
    result_label.config(text=f"Your age: {age} years")
window = tk.Tk()
window.title("Age Calculator")
window.geometry("250x200")
tk.Label(window, text="Day:").pack(pady=5)
day_entry = tk.Entry(window)
day_entry.pack()
tk.Label(window, text="Month:").pack(pady=5)
month_entry = tk.Entry(window)
month_entry.pack()
tk.Label(window, text="Year:").pack(pady=5)
year_entry = tk.Entry(window)
year_entry.pack()
tk.Button(window, text="Calculate", command=calculate_age).pack(pady=20)
result_label = tk.Label(window, text="")
result_label.pack()

window.mainloop()