import tkinter as tk
from calculator_logic import evaluate_expression

# ================= COLORS =================
BG = "#1e1e1e"
DISPLAY_BG = "#252526"
BTN_BG = "#333333"
BTN_FG = "#ffffff"
ACCENT = "#007acc"

# ================= WINDOW =================
root = tk.Tk()
root.title("AirCalc 💙")
root.configure(bg=BG)

# ❌ FIXED HEIGHT MAT USE KARO
# let tkinter auto-adjust
root.minsize(320, 600)

expression = ""
history = []

# ================= MAIN CONTAINER =================
main = tk.Frame(root, bg=BG)
main.grid(row=0, column=0, sticky="nsew")

root.rowconfigure(0, weight=1)
root.columnconfigure(0, weight=1)

# ================= DISPLAY =================
display = tk.Entry(
    main,
    font=("Arial", 20),
    bg=DISPLAY_BG,
    fg=BTN_FG,
    insertbackground=BTN_FG,
    relief="ridge",
    bd=8,
    justify="right"
)
display.grid(row=0, column=0, columnspan=4, sticky="ew", padx=10, pady=10)

# ================= HISTORY =================
history_label = tk.Label(
    main,
    text="History",
    bg=BG,
    fg="white",
    font=("Arial", 12, "bold")
)
history_label.grid(row=1, column=0, columnspan=4, pady=(0, 5))

history_list = tk.Listbox(
    main,
    height=5,
    bg="#2b2b2b",
    fg="white",
    font=("Arial", 11),
    selectbackground=ACCENT
)
history_list.grid(row=2, column=0, columnspan=4, sticky="ew", padx=10)

# ================= EMOJI =================
emoji_label = tk.Label(
    main,
    text="",
    font=("Segoe UI Emoji", 36),
    bg=BG,
    fg="#FFD700"
)
emoji_label.grid(row=3, column=0, columnspan=4, pady=5)

# ================= FUNCTIONS =================
def press(val):
    global expression
    expression += str(val)
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

def clear():
    global expression
    expression = ""
    display.delete(0, tk.END)
    emoji_label.config(text="")

def calculate():
    global expression
    try:
        result = eval(expression)
        if isinstance(result, float):
            result = round(result, 2)

        formatted = f"{result:,}"
        display.delete(0, tk.END)
        display.insert(tk.END, formatted)

        history_entry = f"{expression} = {formatted}"
        history.append(history_entry)
        history_list.insert(tk.END, history_entry)

        if result > 1000:
            emoji_label.config(text="😲")
        elif result > 0:
            emoji_label.config(text="😄")
        elif result == 0:
            emoji_label.config(text="😐")
        else:
            emoji_label.config(text="😢")

        expression = str(result)

    except:
        display.delete(0, tk.END)
        display.insert(tk.END, "Error")
        emoji_label.config(text="😵")
        expression = ""

def use_history(event):
    global expression
    if not history_list.curselection():
        return
    selected = history_list.get(history_list.curselection())
    expression = selected.split("=")[-1].strip()
    display.delete(0, tk.END)
    display.insert(tk.END, expression)

history_list.bind("<<ListboxSelect>>", use_history)

# ================= BUTTONS =================
buttons = [
    ("7",4,0), ("8",4,1), ("9",4,2), ("/",4,3),
    ("4",5,0), ("5",5,1), ("6",5,2), ("*",5,3),
    ("1",6,0), ("2",6,1), ("3",6,2), ("-",6,3),
    ("0",7,0), (".",7,1), ("=",7,2), ("+",7,3),
]

for text,r,c in buttons:
    tk.Button(
        main,
        text=text,
        font=("Arial", 15),
        bg=BTN_BG,
        fg=BTN_FG,
        activebackground=ACCENT,
        width=5,
        height=2,
        command=calculate if text=="=" else lambda t=text: press(t)
    ).grid(row=r, column=c, padx=5, pady=5)

# ================= CLEAR =================
clear_btn = tk.Button(
    main,
    text="CLEAR",
    bg="#b71c1c",
    fg="white",
    font=("Arial", 13),
    command=clear
)
clear_btn.grid(row=8, column=0, columnspan=4, sticky="ew", padx=10, pady=10)

# ================= KEYBOARD =================
def key_input(event):
    if event.char.isdigit() or event.char in "+-*/.":
        press(event.char)
    elif event.keysym == "Return":
        calculate()
    elif event.keysym == "BackSpace":
        global expression
        expression = expression[:-1]
        display.delete(0, tk.END)
        display.insert(tk.END, expression)
    elif event.keysym == "Escape":
        clear()

root.bind("<Key>", key_input)

# ================= RUN =================
root.mainloop()
