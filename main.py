from tkinter import *
from datetime import date
root = Tk()
root.geometry("400x300")
root.title("Age Calculator")
def calculate_age():
    try:
        birth_day = int(day_entry.get())
        birth_month = int(month_entry.get())
        birth_year = int(year_entry.get())

        today = date.today()
        birth_date = date(birth_year, birth_month, birth_day)

        age = today.year - birth_date.year - ((today.month, today.day) < (birth_date.month, birth_date.day))
        result_label.config(text=f"Your age is: {age} years")
    except ValueError:
        result_label.config(text="Please enter valid numbers for Day, Month, and Year.")
    except Exception as e:
        result_label.config(text=f"An error occurred: {e}")
        Label(root, text="Enter your Date of Birth").pack(pady=10)

Label(root, text="Day:").pack()
day_entry = Entry(root)
day_entry.pack()

Label(root, text="Month:").pack()
month_entry = Entry(root)
month_entry.pack()

Label(root, text="Year:").pack()
year_entry = Entry(root)
year_entry.pack()
calculate_button = Button(root, text="Calculate Age", command=calculate_age)
calculate_button.pack(pady=10)

result_label = Label(root, text="")
result_label.pack()

root.mainloop()