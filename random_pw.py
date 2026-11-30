import tkinter as tk
import random
import string
from tkinter import messagebox

def generate_password(length=16):
    char = string.ascii_letters + string.digits + string.punctuation
    return "".join(random.choice(char) for _ in range(length))

def show_password():
    messagebox.showinfo("Your Password", generate_password())

window = tk.Tk()
window.title("Random Password Generator")
window.geometry("350x200")
window.resizable(False, False)

# --- WINDOW COLOR ---
window.configure(bg="#0F172A")


# --- ---

header = tk.Label(text="Welcome to Random Password Generator")

header = tk.Label(
    text="Welcome to Random Password Generator",
    bg="black",
    fg="#F8FAFC",
    font=("System", 15, "bold"),
    width=300,
    height=3,
    )

header.pack()

info = tk.Label(text="This program generates a 16 letter password\nClick the button below to generate your password", 
                font=("System", 15, "bold"))
info.pack(pady=(40, 10))


button = tk.Button(window, text="Click me", font=("System", 15, "bold"), command=show_password)
button.pack(pady=(4, 10))

window.mainloop()