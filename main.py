import tkinter as tk
from tkinter import messagebox


def longest_common_prefix(strings):
    if not strings:
        return ""

    prefix = strings[0]

    for s in strings[1:]:
        while not s.startswith(prefix):
            prefix = prefix[:-1]
            if not prefix:
                return ""

    return prefix


def left_factor_grammar():
    grammar = input_box.get("1.0", tk.END).strip()

    if not grammar:
        messagebox.showerror("Error", "Please enter a grammar.")
        return

    try:
        left, right = grammar.split("->")

        productions = [p.strip() for p in right.split("|")]

        prefix = longest_common_prefix(productions)

        output_box.delete("1.0", tk.END)

        if len(productions) < 2:
            output_box.insert(
                tk.END,
                "At least two productions are required."
            )
            return

        if prefix == "":
            output_box.insert(
                tk.END,
                "No Left Factoring Required."
            )
            return

        new_non_terminal = left + "'"

        remaining = []

        for p in productions:
            rem = p[len(prefix):]

            if rem == "":
                rem = "ε"

            remaining.append(rem)

        result = f"{left} -> {prefix}{new_non_terminal}\n"
        result += f"{new_non_terminal} -> " + " | ".join(remaining)

        output_box.insert(tk.END, result)

    except:
        messagebox.showerror(
            "Format Error",
            "Use format like:\nA->abX|abY"
        )


root = tk.Tk()
root.title("Left Factoring Automation Tool")
root.geometry("800x600")
root.resizable(False, False)

title = tk.Label(
    root,
    text="LEFT FACTORING AUTOMATION TOOL",
    font=("Arial", 18, "bold")
)
title.pack(pady=10)

instruction = tk.Label(
    root,
    text="Enter Grammar Example: A->abX|abY",
    font=("Arial", 11)
)
instruction.pack()

input_box = tk.Text(
    root,
    height=8,
    width=80,
    font=("Consolas", 12)
)
input_box.pack(pady=10)

factor_btn = tk.Button(
    root,
    text="Perform Left Factoring",
    font=("Arial", 12, "bold"),
    command=left_factor_grammar
)
factor_btn.pack(pady=10)

output_label = tk.Label(
    root,
    text="Output",
    font=("Arial", 14, "bold")
)
output_label.pack()

output_box = tk.Text(
    root,
    height=10,
    width=80,
    font=("Consolas", 12)
)
output_box.pack(pady=10)

sample_label = tk.Label(
    root,
    text="Sample Input: A->abX|abY",
    font=("Arial", 10)
)
sample_label.pack()

root.mainloop()