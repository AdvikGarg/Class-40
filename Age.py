from tkinter import *
from datetime import date

# Function to calculate age
def calculate_age():
    day = int(day_entry.get())
    month = int(month_entry.get())
    year = int(year_entry.get())

    today = date.today()

    age = today.year - year

    # Check if birthday has occurred this year
    if (today.month, today.day) < (month, day):
        age -= 1

    result_label.config(text="Present Age = " + str(age) + " years")

# Create window
root = Tk()
root.title("Age Calculator")
root.geometry("350x250")

# Labels and Entry Boxes
Label(root, text="Enter Birth Day:").pack(pady=5)
day_entry = Entry(root)
day_entry.pack()

Label(root, text="Enter Birth Month Number:").pack(pady=5)
month_entry = Entry(root)
month_entry.pack()

Label(root, text="Enter Birth Year:").pack(pady=5)
year_entry = Entry(root)
year_entry.pack()

# Button
Button(root, text="Calculate Age", command=calculate_age).pack(pady=15)

# Result Label
result_label = Label(root, text="Present Age = ")
result_label.pack()

# Run application
root.mainloop()