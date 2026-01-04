from tkinter import *
from datetime import date
root = Tk()
root.title("getting stated with wigets")
root.geometry("400x300")
lbl = Label(text = "Hey! there:",fg = "white",bg = "black",height = 1,width = 300)
name_lable = Label(text = "fullname",bg = "white",fg = "black",height = 1,width = 200)
name_entry = Entry()
def display():
    name = name_entry.get()
    global message
    message = " welcome to the application \n todays date is:"
    greet = "Hello "+name+"\n"
    textbox.insert(END,greet)
    textbox.insert(END,message)
    textbox.insert(END,date.today())
textbox = Text(height=3,width=250)
btn = Button(text = "begin",command = display,height=1,fg = "white",bg = "red")
lbl.pack()
name_lable.pack()
name_entry.pack()
btn.pack()
textbox.pack()
root.mainloop()