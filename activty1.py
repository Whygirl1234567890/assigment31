import tkinter as tk
from tkinter import ttk
import re

def check_strength(event=None):
    password = entry.get()
    score = 0

    # Length rules
    if len(password) > 5:
        score += 1
    if len(password) > 8:
        score += 1
    if len(password) > 12:
        score += 1

    # Character rules
    if re.search(r"[a-z]", password):
        score += 1
    if re.search(r"[A-Z]", password):
        score += 1
    if re.search(r"[0-9]", password):
        score += 1
    if re.search(r"[!@#$%^&*(),.?\":{}|<>]", password):
        score += 1

    # Strength mapping
    if score <= 2:
        strength = "Weak"
        color = "red"
        value = 25
    elif score <= 4:
        strength = "Medium"
        color = "gold"
        value = 50
    elif score <= 6:
        strength = "Strong"
        color = "light green"
        value = 75
    else:
        strength = "Very Strong"
        color = "dark green"
        value = 100

    strength_label.config(text=strength, fg=color)
    progress["value"] = value

# Window
window = tk.Tk()
window.title("Advanced Password Strength Checker")
window.geometry("420x300")
window.resizable(False, False)

# Title
tk.Label(
    window,
    text="Advanced Password Strength Checker",
    font=("Arial", 14, "bold")
).pack(pady=10)

# Entry
entry = tk.Entry(window, show="*", width=32)
entry.pack(pady=5)
entry.bind("<KeyRelease>", check_strength)

# Strength label
strength_label = tk.Label(
    window,
    text="",
    font=("Arial", 12, "bold")
)
strength_label.pack(pady=8)

# Progress bar
progress = ttk.Progressbar(
    window,
    orient="horizontal",
    length=280,
    mode="determinate"
)
progress.pack(pady=10)

# Hints
tk.Label(
    window,
    text="Use uppercase, lowercase, numbers & symbols",
    font=("Arial", 9)
).pack(pady=5)

window.mainloop()

