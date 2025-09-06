import tkinter as tk

# Function to update the entry field
def click(event):
    text = event.widget.cget("text")
    if text == "=":
        try:
            result = str(eval(entry.get()))
            entry_var.set(result)
        except Exception:
            entry_var.set("Error")
    elif text == "C":
        entry_var.set("")
    else:
        entry_var.set(entry_var.get() + text)

# Create main window
root = tk.Tk()
root.title("Realistic Calculator")
root.geometry("400x500")
root.resizable(False, False)

# Entry widget
entry_var = tk.StringVar()
entry = tk.Entry(root, textvar=entry_var, font="Arial 24", bd=5, relief=tk.RIDGE, justify="right")
entry.pack(fill="both", ipadx=8, pady=10, padx=10)

# Frame for buttons
btns_frame = tk.Frame(root)
btns_frame.pack()

# Button layout
buttons = [
    ['7', '8', '9', '/'],
    ['4', '5', '6', '*'],
    ['1', '2', '3', '-'],
    ['0', '.', 'C', '+'],
    ['=']
]

# Create buttons dynamically
for i, row in enumerate(buttons):
    row_frame = tk.Frame(btns_frame)
    row_frame.pack(expand=True, fill="both")
    for j, btn_text in enumerate(row):
        btn = tk.Button(row_frame, text=btn_text, font="Arial 20", relief=tk.RAISED, bd=3)
        btn.pack(side="left", expand=True, fill="both")
        btn.bind("<Button-1>", click)

root.mainloop()
