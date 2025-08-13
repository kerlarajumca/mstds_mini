import tkinter as tk

# Create the main Tkinter window
root = tk.Tk()

# Set the title of the window
root.title("Welcome Message !!!")

# Define a bold font for the label
bold_font = ("Arial", 15, "bold")

# Creating a button with a command to update the label text
button = tk.Button(root, text="Click Me", command=lambda:welcome_label.config(text="Welcome to Python Programming world!"))

# Place the button in the window
button.pack()  

# Creating a label with an empty text and the specified bold font
welcome_label = tk.Label(root, text="", font=bold_font)

# Place the label in the window
welcome_label.pack()  

# Start the Tkinter event loop
root.mainloop()
