import tkinter as tk

root = tk.Tk()
root.geometry("400x300")

# Place a label at absolute coordinates
label1 = tk.Label(root, text="Absolute Position")
label1.place(x=50, y=50)

# Place a button relatively, anchored to the center
button1 = tk.Button(root, text="Relative & Centered")
button1.place(relx=0.5, rely=0.5, anchor="center")

root.mainloop()