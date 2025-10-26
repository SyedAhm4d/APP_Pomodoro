from tkinter import *

# Global variables
hours = 0
minutes = 0
seconds = 0
running = False

def update_time():
    global hours, minutes, seconds
    if running:
        seconds += 1
        if seconds == 60:
            seconds = 0
            minutes += 1
        if minutes == 60:
            minutes = 0
            hours += 1
        label.config(text=f"{hours:02}:{minutes:02}:{seconds:02}")
        root.after(1000, update_time)

def toggle():
    global running
    running = not running
    if running:
        start_stop_btn.config(text="Stop")
        update_time()
    else:
        start_stop_btn.config(text="Start")

def reset():
    global hours, minutes, seconds, running
    running = False
    start_stop_btn.config(text="Start")
    hours = minutes = seconds = 0
    label.config(text="00:00:00")

# GUI setup
root = Tk()
root.title("Stopwatch")
root.geometry("280x120")
root.resizable(False, False)

label = Label(root, text="00:00:00", font=("Helvetica", 30))
label.pack(pady=20)

start_stop_btn = Button(root, text="Start", width=10, command=toggle)
start_stop_btn.pack(side=LEFT, padx=10)

reset_btn = Button(root, text="Reset", width=10, command=reset)
reset_btn.pack(side=LEFT)

root.mainloop()