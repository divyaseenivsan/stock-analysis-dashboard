# test_tkinter.py
import tkinter as tk
from tkinter import messagebox

print("Starting Tkinter test...")

root = tk.Tk()
root.title("Tkinter Test")
root.geometry("300x200")

# Simple label
label = tk.Label(root, text="Tkinter is working!", font=("Arial", 14))
label.pack(pady=50)

# Optional: Button to test interaction
def show_message():
    messagebox.showinfo("Test", "Tkinter GUI works!")

btn = tk.Button(root, text="Click Me", command=show_message)
btn.pack(pady=10)

root.mainloop()
