from tkinter import *
from tkinter import messagebox

root=Tk()
root.geometry("200x200")

def msg():
    messagebox.askretrycancel("ALERT!","virus found")

btn=Button(root,text="scan for detection of virus",command=msg)
btn.place(x=40,y=80)
root.mainloop()

