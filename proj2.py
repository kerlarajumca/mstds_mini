import tkinter as tk
def display_grade():
# Get user input from the entry widget and convert it to uppercase
    user_input = entry.get().upper()
# Check the user input and display the corresponding grade description
    if user_input == 'O':
        result_label.config(text="Outstanding")
    elif user_input == 'A':
        result_label.config(text="Very Good")
    elif user_input == 'B':
        result_label.config(text="Good")
    elif user_input == 'C':
        result_label.config(text="Average")
    elif user_input == 'F':
        result_label.config(text="Fail")
    else:
# Display an error message for invalid grades
        result_label.config(text="Invalid Grade")
# Create the main window
root = tk.Tk()
root.title("Grade Display Program")
# Create and place widgets
# Label to instruct the user to enter a grade
label = tk.Label(root, text="Enter Grade (O, A, B, C, F):")
label.pack(pady=10)
# Entry widget for user to input a grade
entry = tk.Entry(root)
entry.pack(pady=10)
# Button to submit the grade and trigger the display_grade function
submit_button = tk.Button(root, text="Submit",
command=display_grade)
submit_button.pack(pady=10)
# Label to display the result or error message based on the entered grade
result_label = tk.Label(root, text="")
result_label.pack(pady=10)
# Start the Tkinter event loop
root.mainloop()
