import tkinter as tk
from tkinter import messagebox
import random
import string


# ---------- Password Logic ----------
def generate_password():
    try:
        length = int(length_entry.get())

        if length < 4:
            messagebox.showerror("Error", "Length must be at least 4")
            return

        characters = ""

        if var_lower.get():
            characters += string.ascii_lowercase

        if var_upper.get():
            characters += string.ascii_uppercase

        if var_digits.get():
            characters += string.digits

        if var_symbols.get():
            characters += string.punctuation

        if characters == "":
            messagebox.showerror("Error", "Select at least one character type")
            return

        exclude = exclude_entry.get()
        characters = ''.join(c for c in characters if c not in exclude)

        if not characters:
            messagebox.showerror("Error", "All characters excluded!")
            return

        password = ''.join(random.choice(characters) for _ in range(length))

        password_var.set(password)

    except ValueError:
        messagebox.showerror("Error", "Enter valid number!")


# ---------- Copy to Clipboard ----------
def copy_password():
    pwd = password_var.get()
    if pwd:
        root.clipboard_clear()
        root.clipboard_append(pwd)
        messagebox.showinfo("Copied", "Password copied!")
    else:
        messagebox.showwarning("Warning", "Generate password first")


# ---------- GUI ----------
root = tk.Tk()
root.title("Random Password Generator")
root.geometry("400x400")

# Length
tk.Label(root, text="Password Length").pack()
length_entry = tk.Entry(root)
length_entry.pack()
length_entry.insert(0, "12")

# Options
var_lower = tk.BooleanVar(value=True)
var_upper = tk.BooleanVar(value=True)
var_digits = tk.BooleanVar(value=True)
var_symbols = tk.BooleanVar(value=False)

tk.Checkbutton(root, text="Include Lowercase", variable=var_lower).pack()
tk.Checkbutton(root, text="Include Uppercase", variable=var_upper).pack()
tk.Checkbutton(root, text="Include Numbers", variable=var_digits).pack()
tk.Checkbutton(root, text="Include Symbols", variable=var_symbols).pack()

# Exclude Characters
tk.Label(root, text="Exclude Characters").pack()
exclude_entry = tk.Entry(root)
exclude_entry.pack()

# Generate Button
tk.Button(root, text="Generate Password", command=generate_password).pack(pady=10)

# Output
password_var = tk.StringVar()
tk.Entry(root, textvariable=password_var, width=30).pack()

# Copy Button
tk.Button(root, text="Copy to Clipboard", command=copy_password).pack(pady=5)

root.mainloop()