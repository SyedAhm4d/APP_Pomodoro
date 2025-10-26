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
# ---------------------------- TIMER RESET ------------------------------- #
turn = 'work'
seconds = 0
reset_clicked = True
complete_cycle=''
check_str = ""

def reset_timer():
    global reset_clicked
    reset_clicked = True
    start_button.config(text='Start', command=start_timer)
    reset_time()
def stop_timer():
    global reset_clicked
    reset_clicked = True
    start_button.config(text='Start', command=continue_countdown)

# ---------------------------- TIMER MECHANISM ------------------------------- #
def start_timer():
    global reset_clicked, seconds, turn
    reset_clicked = False
    if turn=='work':
        seconds = WORK_MIN * 60
    if turn=='rest':
        seconds = SHORT_BREAK_MIN * 60
    if turn=='long_rest':
        seconds = LONG_BREAK_MIN * 60
    start_countdown()
def continue_countdown():
    global reset_clicked
    reset_clicked = False
    start_countdown()

# ---------------------------- COUNTDOWN MECHANISM ------------------------------- #
def start_countdown():
    global seconds, turn
    if not reset_clicked:
        minutes = int(seconds / 60)
        secs = seconds % 60
        canvas.itemconfig(timer_text, text=f'{minutes:02}:{secs:02}')
        start_button.config(text='Stop', command=stop_timer)
        if seconds > 0:
            # noinspection PyTypeChecker
            window.after(1000, start_countdown)
            seconds -= 1
        else:
            if turn == 'work':
                turn='rest'
                start_button.config(text='Start', command=start_timer)
            elif turn == 'rest':
                turn='work'
                start_button.config(text='Start', command=start_timer)
                increase()
            else:
                turn='work'
                start_button.config(text='Start', command=start_timer)
                increase()

# ---------------------------- UI SETUP ------------------------------- #
window = Tk('The Pomodoro App')
window.config(padx=100, pady=100)
window.config(bg=YELLOW)

canvas = Canvas(width=224, height=224, bg=YELLOW, highlightthickness=0)
img = PhotoImage(file="tomato.png")
canvas.create_image(112, 112, image=img)
timer_text = canvas.create_text(115, 130, text='00:00', font=(FONT_NAME, 30, 'bold'), fill='white')

heading_label = Label(foreground=GREEN, font=(FONT_NAME, 30, 'bold'), bg=YELLOW, text='Timer', padx=10)
check_mark = Label(foreground=GREEN, font=(FONT_NAME, 15, 'bold'), bg=YELLOW)

def reset_time():
    canvas.itemconfig(timer_text, text='00:00')
def increase():
    global check_str,complete_cycle,turn
    check_str += '✔'
    if check_str=='✔✔✔✔':
        turn='long_rest'
        start_button.config(text='Start', command=start_timer)
    if check_str=='✔✔✔✔✔':
        check_mark['text'] = ''
        check_str=''
        complete_cycle += '⭐'
    check_mark['text'] = str(complete_cycle)+str(check_str)

start_button = Button(padx=10, bg=PINK, text='Start', command=start_timer)
reset_button = Button(padx=10, bg=PINK, text='Reset', command=reset_timer)

#Columns are 0,1,2 and rows are 0,1,2,3
canvas.grid(column=1, row=1)
heading_label.grid(column=1, row=0)
start_button.grid(column=0, row=2)
reset_button.grid(column=2, row=2)
check_mark.grid(column=1, row=3)
window.tk.mainloop()
