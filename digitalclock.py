from tkinter import Tk, Label
import time

window = Tk()
window.title("Digital Clock")
window.geometry("600x300")
window.configure(bg="steelblue")

label = Label(window, font=("Arial Black", 50, "bold"), bg="steelblue", fg="white")
label.pack(pady=100)

def update_time():
    current_time = time.strftime("%H:%M:%S")
    label.config(text=current_time)
    label.after(1000, update_time)

update_time()
window.mainloop()