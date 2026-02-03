import tkinter as tk
from tkinter import messagebox
import random
import string

def generate_password():
    try:
        length = int(length_entry.get())

        if length <= 0:
            messagebox.showwarning("Invalid Input", "Length must be greater than 0")
            return

        characters = string.ascii_letters + string.digits + string.punctuation
        password = ''.join(random.choice(characters) for _ in range(length))

        result_entry.delete(0, tk.END)
        result_entry.insert(0, password)

    except ValueError:
        messagebox.showerror("Error", "Please enter a valid number")

def copy_password():
    password = result_entry.get()
    if password:
        root.clipboard_clear()
        root.clipboard_append(password)
        messagebox.showinfo("Copied", "Password copied to clipboard!")

root = tk.Tk()
root.title("Password Generator")
root.geometry("420x320")
root.resizable(False, False)
root.configure(bg="#1e1e2f")

title = tk.Label(
    root,
    text="🔐 Password Generator",
    font=("Segoe UI", 18, "bold"),
    bg="#1e1e2f",
    fg="#ffffff"
)
title.pack(pady=15)

frame = tk.Frame(root, bg="#1e1e2f")
frame.pack(pady=10)

tk.Label(
    frame,
    text="Password Length:",
    font=("Segoe UI", 11),
    bg="#1e1e2f",
    fg="#cccccc"
).grid(row=0, column=0, padx=5)

length_entry = tk.Entry(
    frame,
    font=("Segoe UI", 12),
    width=10,
    justify="center"
)
length_entry.grid(row=0, column=1, padx=5)

generate_btn = tk.Button(
    root,
    text="Generate Password",
    font=("Segoe UI", 11, "bold"),
    bg="#6c63ff",
    fg="white",
    relief="flat",
    padx=10,
    pady=6,
    command=generate_password
)
generate_btn.pack(pady=15)

result_entry = tk.Entry(
    root,
    font=("Consolas", 12),
    width=32,
    justify="center",
    bd=2
)
result_entry.pack(pady=10)

copy_btn = tk.Button(
    root,
    text="Copy to Clipboard",
    font=("Segoe UI", 10),
    bg="#00b894",
    fg="white",
    relief="flat",
    padx=10,
    pady=5,
    command=copy_password
)
copy_btn.pack(pady=10)

root.mainloop()
