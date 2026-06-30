import tkinter as tk

# ----------------------------
# Window
# ----------------------------
root = tk.Tk()
root.title("Calculator")
root.geometry("380x600")
root.configure(bg="#1E1E1E")
root.resizable(False, False)

expression = ""

# ----------------------------
# Functions
# ----------------------------
def press(value):
    global expression
    expression += str(value)
    display_var.set(expression)

def clear():
    global expression
    expression = ""
    display_var.set("")

def backspace():
    global expression
    expression = expression[:-1]
    display_var.set(expression)

def equal():
    global expression
    try:
        expression = str(eval(expression))
        display_var.set(expression)
    except:
        display_var.set("Error")
        expression = ""

# ----------------------------
# Display
# ----------------------------
display_var = tk.StringVar()

display = tk.Entry(
    root,
    textvariable=display_var,
    font=("Segoe UI", 30),
    justify="right",
    bd=0,
    bg="#252526",
    fg="white",
    insertbackground="white"
)
display.pack(fill="x", padx=20, pady=20, ipady=20)

# ----------------------------
# Button Colors
# ----------------------------
BG = "#1E1E1E"
BTN = "#333333"
BTN_HOVER = "#444444"
OP = "#007ACC"
OP_HOVER = "#1A8DDB"
CLEAR = "#C0392B"
CLEAR_HOVER = "#E74C3C"

# ----------------------------
# Hover Effect
# ----------------------------
def hover(widget, enter, leave):
    widget.bind("<Enter>", lambda e: widget.config(bg=enter))
    widget.bind("<Leave>", lambda e: widget.config(bg=leave))

# ----------------------------
# Create Buttons
# ----------------------------
frame = tk.Frame(root, bg=BG)
frame.pack(expand=True, fill="both", padx=10, pady=10)

buttons = [
    ["C","⌫","(",")"],
    ["7","8","9","/"],
    ["4","5","6","*"],
    ["1","2","3","-"],
    ["0",".","=","+"]
]

for r, row in enumerate(buttons):
    frame.rowconfigure(r, weight=1)

for c in range(4):
    frame.columnconfigure(c, weight=1)

for r, row in enumerate(buttons):
    for c, text in enumerate(row):

        if text == "=":
            cmd = equal
            color = OP
            hover_color = OP_HOVER

        elif text == "C":
            cmd = clear
            color = CLEAR
            hover_color = CLEAR_HOVER

        elif text == "⌫":
            cmd = backspace
            color = BTN
            hover_color = BTN_HOVER

        else:
            cmd = lambda t=text: press(t)
            color = BTN
            hover_color = BTN_HOVER

        btn = tk.Button(
            frame,
            text=text,
            command=cmd,
            font=("Segoe UI", 22, "bold"),
            bg=color,
            fg="white",
            activebackground=hover_color,
            activeforeground="white",
            relief="flat",
            bd=0,
            cursor="hand2"
        )

        hover(btn, hover_color, color)

        btn.grid(
            row=r,
            column=c,
            sticky="nsew",
            padx=6,
            pady=6,
            ipadx=10,
            ipady=20
        )

root.mainloop()