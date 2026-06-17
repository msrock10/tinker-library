from tkinter import *
from datetime import date

root = Tk()
root.title("getting started with widgets")
root.geometry('400x300')

lbl = Label(root, text="hello there",fg="white", bg="#0004ff", font=("Arial", 16))

name_lbl=Label(root, text="enter your name",bg="#fdf000", font=("Arial", 12))
name_entry=Entry(root, width=20)

def display():
    name = name_entry.get()
    global message
    message = "welcome to the application\n todays date is:"
    greet="hello "+name+"\n"
    text_box.insert(END, greet)
    text_box.insert(END, message)
    text_box.insert(END, date.today())

text_box=Text(height=3)

btn = Button(root, text="begin", command=display,height=1,  bg="#00ff00", fg="white")

lbl.pack()
name_lbl.pack()
name_entry.pack()
btn.pack()
text_box.pack()

root.mainloop()
