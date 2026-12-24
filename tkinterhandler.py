from tkinter import *

window=Tk()
window.title("EVENT HANDLER")
window.geometry("100x100")

def handle_keypress(event):
    print(event.char)

window.bind("<Key>",handle_keypress)

def handle_click(event):
    print("\n button clicked!!")

button= Button(text="click me!!")
button.pack()

button.bind("<Button>",handle_click)
window.mainloop()


