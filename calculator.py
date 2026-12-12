import tkinter as tk
from tkinter import messagebox
import ast
import operator

# Safe mathematical operations (no eval)
operations = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
    ast.USub: operator.neg,
    ast.UAdd: operator.pos,
}


def calculate_expression(expression):
    def evaluate(node):
        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.BinOp) and type(node.op) in operations:
            left = evaluate(node.left)
            right = evaluate(node.right)

            if isinstance(node.op, ast.Div) and right == 0:
                raise ZeroDivisionError("Cannot divide by zero")
            if isinstance(node.op, ast.Pow) and abs(right) > 100:
                raise ValueError("Power too large")

            return operations[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and type(node.op) in operations:
            return operations[type(node.op)](evaluate(node.operand))

        raise ValueError("Invalid expression")

    return evaluate(ast.parse(expression, mode="eval").body)


just_calculated = False


def press(value):
    global just_calculated
    if just_calculated and str(value) not in "+-*/%":
        display.delete(0, tk.END)
    just_calculated = False
    display.insert(tk.END, str(value))


def clear():
    global just_calculated
    just_calculated = False
    display.delete(0, tk.END)


def backspace():
    current = display.get()
    display.delete(0, tk.END)
    display.insert(0, current[:-1])


def equal(event=None):
    global just_calculated
    try:
        expression = display.get().strip()
        if not expression:
            return
        result = calculate_expression(expression)
        if isinstance(result, float):
            result = round(result, 10)
        display.delete(0, tk.END)
        display.insert(tk.END, str(result))
        history.insert(tk.END, f"{expression} = {result}")
        just_calculated = True
    except ZeroDivisionError:
        messagebox.showerror("Error", "Cannot divide by zero")
    except Exception:
        messagebox.showerror("Error", "Invalid calculation")


# Main window
root = tk.Tk()
root.title("Vivek Professional Calculator")
root.geometry("420x700")
root.configure(bg="#172033")
root.resizable(False, False)

tk.Label(
    root, text="VIVEK CALCULATOR",
    font=("Arial", 18, "bold"), bg="#172033", fg="white"
).pack(pady=15)

display = tk.Entry(
    root, font=("Arial", 24), justify="right", bd=0,
    bg="#26344d", fg="white", insertbackground="white"
)
display.pack(fill="x", padx=15, ipady=15, pady=10)

button_frame = tk.Frame(root, bg="#172033")
button_frame.pack(padx=10, pady=10)

buttons = [
    ["AC", "⌫", "%", "/"],
    ["7", "8", "9", "*"],
    ["4", "5", "6", "-"],
    ["1", "2", "3", "+"],
    ["00", "0", ".", "="],
]

for r, row in enumerate(buttons):
    for c, value in enumerate(row):
        if value == "AC":
            command = clear
        elif value == "⌫":
            command = backspace
        elif value == "=":
            command = equal
        else:
            command = lambda v=value: press(v)

        color = "#f39c12" if value in ["/", "*", "-", "+", "="] else "#34445f"

        tk.Button(
            button_frame, text=value, font=("Arial", 17, "bold"),
            bg=color, fg="white",
            activebackground="#526783", activeforeground="white",
            bd=0, width=5, height=2, command=command
        ).grid(row=r, column=c, padx=4, pady=4)

tk.Label(
    root, text="Calculation History",
    font=("Arial", 12, "bold"), bg="#172033", fg="white"
).pack(pady=5)

history = tk.Listbox(
    root, height=5, bg="#26344d", fg="white",
    font=("Arial", 10), bd=0
)
history.pack(fill="x", padx=15, pady=5)

root.bind("<Return>", equal)

root.mainloop()
