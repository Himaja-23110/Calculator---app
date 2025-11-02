import tkinter as tk
from tkinter import ttk

# --- Colors & Style Setup ---
BG_COLOR = "#1e1e1e"
BTN_COLOR = "#333333"
BTN_HOVER = "#444444"
TEXT_COLOR = "#ffffff"
EQUAL_COLOR = "#0078D7"
CLEAR_COLOR = "#D32F2F"

# --- Functions ---
def on_button_click(char):
    current_text = entry.get()
    if char in "*/+." and (not current_text or current_text[-1] in "*/+."):
        return
    entry.insert(tk.END, char)

def clear_entry():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        entry.delete(0, tk.END)
        entry.insert(tk.END, str(result))
    except Exception:
        entry.delete(0, tk.END)
        entry.insert(tk.END, "Error")

def on_enter(e):
    e.widget["background"] = BTN_HOVER

def on_leave(e):
    e.widget["background"] = e.widget.default_bg

# --- Main Window ---
root = tk.Tk()
root.title("Modern Calculator")
root.geometry("310x420")
root.resizable(False, False)
root.configure(bg=BG_COLOR)

# --- Display Entry ---
entry = tk.Entry(root, width=20, font=("Poppins", 22, "bold"),
                 bd=5, relief=tk.FLAT, justify='right', bg="#f8f8f8", fg="#000")
entry.grid(row=0, column=0, columnspan=4, pady=15, padx=10, ipady=10, sticky="nsew")

# --- Buttons Layout ---
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('=', 4, 2), ('+', 4, 3)
]

# --- Create Buttons ---
for (text, row, col) in buttons:
    if text == '=':
        color = EQUAL_COLOR
    elif text == '/':
        color = "#009688"
    elif text == '*':
        color = "#AB47BC"
    elif text == '-':
        color = "#FF9800"
    elif text == '+':
        color = "#03A9F4"
    else:
        color = BTN_COLOR

    btn = tk.Button(root, text=text, font=("Poppins", 16, "bold"),
                    bg=color, fg=TEXT_COLOR, bd=0, activebackground=BTN_HOVER,
                    activeforeground=TEXT_COLOR,
                    command=lambda t=text: calculate() if t == '=' else on_button_click(t))
    btn.grid(row=row, column=col, sticky="nsew", padx=3, pady=3)
    btn.default_bg = color
    btn.bind("<Enter>", on_enter)
    btn.bind("<Leave>", on_leave)

# --- Clear Button ---
clear_btn = tk.Button(root, text="C", font=("Poppins", 16, "bold"),
                      bg=CLEAR_COLOR, fg="white", bd=0,
                      activebackground="#e53935", activeforeground="white",
                      command=clear_entry)
clear_btn.grid(row=5, column=0, columnspan=4, sticky="nsew", padx=3, pady=3)
clear_btn.default_bg = CLEAR_COLOR
clear_btn.bind("<Enter>", on_enter)
clear_btn.bind("<Leave>", on_leave)

# --- Grid Resize Config ---
for i in range(6):
    root.grid_rowconfigure(i, weight=1)
for i in range(4):
    root.grid_columnconfigure(i, weight=1)

# --- Run App ---
root.mainloop()
