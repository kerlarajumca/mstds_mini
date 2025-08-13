from tkinter import *

root=Tk(className="grid demo")

b1=Button(root,text="button1")
b1.grid(row=0,column=0)

b2=Button(root,text="button2")
b2.grid(row=1,column=1)

root.mainloop()