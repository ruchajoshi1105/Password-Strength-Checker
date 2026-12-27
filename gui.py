import tkinter as tk
from main import check_strength

def check_password():
    password = password_entry.get()

    if not password:
        result.config(text="Enter a password", fg="white")
        bar.delete("all")
        tips.config(text="")
        return

    strength, score, suggestions = check_strength(password)

    if strength == "Weak":
        color = "red"
    elif strength == "Medium":
        color = "orange"
    else:
        color = "lightgreen"

    result.config(
        text="Strength: " + strength,
        fg=color
    )

    bar.delete("all")
    bar.create_rectangle(
        0, 0, score * 60, 15,
        fill=color, outline=""
    )

    if suggestions:
        tips.config(text="\n".join(suggestions))
    else:
        tips.config(text="All basic checks passed!")

def toggle_password():
    if password_entry.cget("show") == "*":
        password_entry.config(show="")
        show_button.config(text="Hide Password")
    else:
        password_entry.config(show="*")
        show_button.config(text="Show Password")

root = tk.Tk()
root.title("Password Strength Checker")
root.geometry("500x550")
root.configure(bg="#101820")

heading = tk.Label(
    root,
    text="Password Strength Checker",
    font=("Arial", 20, "bold"),
    bg="#101820",
    fg="white"
)
heading.pack(pady=25)

label = tk.Label(
    root,
    text="Enter a sample password",
    bg="#101820",
    fg="white"
)
label.pack()

password_entry = tk.Entry(
    root,
    font=("Arial", 16),
    show="*",
    width=25
)
password_entry.pack(pady=15)

show_button = tk.Button(
    root,
    text="Show Password",
    command=toggle_password
)
show_button.pack()

check_button = tk.Button(
    root,
    text="Check Password",
    command=check_password,
    bg="#007BFF",
    fg="white",
    font=("Arial", 12, "bold")
)
check_button.pack(pady=15)

result = tk.Label(
    root,
    text="Strength: Not Checked",
    font=("Arial", 14),
    bg="#101820",
    fg="white"
)
result.pack(pady=10)

bar = tk.Canvas(
    root,
    width=300,
    height=15,
    bg="#444444",
    highlightthickness=0
)
bar.pack(pady=10)

tips = tk.Label(
    root,
    text="",
    font=("Arial", 11),
    bg="#101820",
    fg="white",
    justify="left"
)
tips.pack(pady=15)

root.mainloop()