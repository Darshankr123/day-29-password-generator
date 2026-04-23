import math
import tkinter
from pydoc import text
from tkinter import *

# ---------------------------- CONSTANTS ------------------------------- #
PINK = "#e2979c"
RED = "#e7305b"
GREEN = "#9bdeac"
YELLOW = "#f7f5dd"
FONT_NAME = "Courier"
WORK_MIN = 25
SHORT_BREAK_MIN = 5
LONG_BREAK_MIN = 20
check_mark = "✓"
reps = 0
timer = None

# ---------------------------- TIMER RESET ------------------------------- #

def reset():
    window.after_cancel(timer)
    canvas.itemconfig(timer_text, text=f"00:00")
    label.config(text="Timer")
    check_mark_text.config(text="")
    global reps
    reps = 0
# ---------------------------- TIMER MECHANISM ------------------------------- #

def start_timer():
    global reps
    reps+=1

    work_secs = WORK_MIN * 60
    short_break_secs = SHORT_BREAK_MIN * 60
    long_break_secs = LONG_BREAK_MIN * 60

    if reps % 8 == 0 :
        # 8th rep
        count_down(long_break_secs)
        label.config(text="Break",fg=RED)
    elif reps % 2 == 0:
        # 2nd/4th/6th
        count_down(short_break_secs)
        label.config(text="Break",fg=PINK)
    else:
        # 1st/3rd/5th/7th
        count_down(work_secs)
        label.config(text="Work",fg=GREEN)


    # count_down(5*60)

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #

def count_down(count):
    count_min = math.floor( count / 60)
    count_sec = count % 60
    # print(count)

    if count_sec < 10:
        count_sec = f"0{count_sec}"

    canvas.itemconfig(timer_text,text=f"{count_min }:{count_sec}")

    if count>0:
        global timer
        timer = window.after(1000,count_down,count-1)
    else:
        start_timer()
        mark = ""
        work_sessions = math.floor(reps/2)
        for _ in range(work_sessions):
            mark = "✔"
        check_mark_text.config(text=mark)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Pomodoro")
window.config(padx=100,pady=50,bg=YELLOW)


label = tkinter.Label(text="Timer",fg=GREEN,bg=YELLOW,font=(FONT_NAME,50))
label.grid(column=2,row=0)

canvas = Canvas(width=200,height=224,bg=YELLOW)
tomato_img = PhotoImage(file="tomato.png")
canvas.create_image(102,112,image=tomato_img)
timer_text = canvas.create_text(102,130,text="00:00",fill="white",font=(FONT_NAME,35,"bold"))
canvas.grid(column=2,row=2)




start_button = tkinter.Button(text="Start",command=start_timer)
start_button.grid(column=1,row=3)

reset_button = tkinter.Button(text="Reset",command=reset)
reset_button.grid(column=3,row=3)

check_mark_text = tkinter.Label(bg=YELLOW,fg=GREEN,font=(FONT_NAME,20))
check_mark_text.grid(column=2,row=4)


window.mainloop()
