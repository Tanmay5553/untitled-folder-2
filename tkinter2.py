from tkinter import *
from datetime import date

root=Tk()
root.title("getting started with widgets")
root.geometry('400x500')

lb1= Label(text="hey there!",fg="white",bg="green",height=1,width=300)
namelb1=Label(text="Full name",bg="blue")
name_entry=Entry()

def display():
    name=name_entry.get()
    global message

    message="welcome to application! \n todays date is: "
    greet="hello"+name+"\n"

    text_box.insert(END,greet)
    text_box.insert(END,message)
    text_box.insert(END,date.today())



text_box=Text(height=3,fg="white")

btn=Button(text="Begin",command=display,height=1,bg="yellow",fg="black")
lb1.pack()
namelb1.pack()
name_entry.pack()
btn.pack()
text_box.pack()
root.mainloop()


