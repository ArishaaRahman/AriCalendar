from time import strftime

from _datetime import timedelta

import calendar


from tkinter import *

window=Tk()
window.geometry("1000x700")
from tkinter import ttk
from tkcalendar import*
import datetime
nb=ttk.Notebook(window)

def timeRN():
    Today=datetime.date.today()
    formattedDate=Today.strftime("%Y")
    CurrentDate.config(text=formattedDate)


CurrentDate=Label(window, text="", font="Arial, 24")
CurrentDate.pack(side=TOP)
timeRN()
today=datetime.date.today()

Frame1= ttk.Frame(nb)
Frame2 = ttk.Frame(nb)
Frame3= ttk.Frame(nb)
Frame4 = ttk.Frame(nb)

Label1= ttk.Label(Frame1, text="")
Label1.pack(pady=40, padx=40)
Label2= ttk.Label(Frame2, text="")
Label2.pack(pady=40, padx=40)
Label3= ttk.Label(Frame3, text="")
Label3.pack(pady=40, padx=40)
Label4= ttk.Label(Frame4, text="")
Label4.pack()

Frame1.pack(fill=BOTH, expand=True, side=LEFT)
Frame2.pack(fill=BOTH, expand=True)
Frame3.pack(fill=BOTH, expand=True)
Frame4.pack(fill=BOTH, expand=True)

nb.add(Frame1, text="Day")
nb.add(Frame2, text="Week")
nb.add(Frame3, text="Month")
nb.add(Frame4, text="Year")
nb.pack()

months=12
rows=3
cols=4
month_num=1

for r in range(rows):
    row_frame = Frame(Frame4)
    row_frame.pack(side="top", fill="x")  # stack rows vertically

    for c in range(cols):
        if month_num > months:
            break

        month_frame = Frame(row_frame, bd=2, relief="groove")
        month_frame.pack(side="left", padx=10, pady=15)


        month_name = calendar.month_name[month_num]
        Label(month_frame, text=f"{month_name} 2025", font=("Arial", 10, "bold")).pack()


        header_frame = Frame(month_frame)
        header_frame.pack()
        for day in ["Su", "Mo", "Tu", "We", "Th", "Fr", "Sa"]:
            Label(header_frame, text=day, width=3, borderwidth=1, relief="solid").pack(side="left")


        for week in calendar.monthcalendar(2025, month_num):
            week_frame = Frame(month_frame)
            week_frame.pack()
            for day in week:
                text = f"{day:2}" if day != 0 else "  "
                Label(week_frame, text=text, width=3, borderwidth=1, relief="solid").pack(side="left")

        month_num += 1

cal=Calendar(Frame3, selectmode='day', year=today.year, month=today.month, day=today.day, font=('Arial', 40), showweeknumbers=False)
cal.pack(pady=20)


start=today-timedelta(days=(today.weekday()+1)%7)
end=[start+timedelta(days=i) for i in range(7)]

for d in end:
    lbl=Label(Frame2, text=d.strftime("%a\n%b %d"))
    lbl.pack(side=LEFT, padx=3)

for hour in range(24):
    text=f"{hour:02}:00"
    lbl=Label(Frame1, text=text)
    lbl.pack()

def get_selected_date():
    selected_date=cal.get_date()
    date_label.config(text=f"Selected Date: {selected_date}")

select_button= Button(Frame1, text="Get Selected Date", command=get_selected_date)
select_button.pack(pady=10)

cald=Calendar(Frame1, selectmode="day", date_pattern="dd/mm/yyyy")
cald.pack(pady=20, side=TOP)

date_label=Label(Frame1, text="Selected Date: ")
date_label.pack()

window.mainloop()
