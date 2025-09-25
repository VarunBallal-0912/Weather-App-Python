import tkinter as tk
from tkinter import messagebox

# Create main window
window = tk.Tk()
window.title("Hello")
window.geometry("500x200")

# Create labels and entry fields
name_label = tk.Label(window, text="Name")
name_label.pack(pady=10)
name_entry = tk.Entry(window)
name_entry.pack(pady=10)

email_label = tk.Label(window, text="Email")
email_label.pack(pady=10)
email_entry = tk.Entry(window)
email_entry.pack(pady=10)

# Define submit function
def submit():
    name = name_entry.get()
    email = email_entry.get()
    
    # Check if fields are filled
    if name and email:
        messagebox.showinfo("Success", "Registration successful")
    else:
        messagebox.showwarning("Error", "Please fill the form")

# Create submit button (outside of the submit function)
submit_button = tk.Button(window, text="Submit", command=submit)
submit_button.pack(pady=10)

# Run the application
window.mainloop()