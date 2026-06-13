import tkinter as tk

root = tk.Tk()
root.title("Modern Calculator")
root.geometry("320x450")
root.resizable(False, False)

expression = ""

def press(key):
    global expression
    expression += str(key)
    input_text.set(expression)

def clear():
    global expression
    expression = ""
    input_text.set("")

def calculate():
    global expression
    try:
        result = str(eval(expression))
        input_text.set(result)
        expression = result
    except:
        input_text.set("Error")
        expression = ""

input_text = tk.StringVar()
entry = tk.Entry(root, textvariable=input_text, font=("Arial", 22), bd=10, relief=tk.RIDGE, justify="right")
entry.pack(fill="both", ipadx=8, ipady=20, padx=10, pady=10)

buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('C', '0', '=', '+')
]

frame = tk.Frame(root)
frame.pack()

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")
    
    for btn in row:
        action = lambda x=btn: press(x)

        if btn == "=":
            action = calculate
        if btn == "C":
            action = clear

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 18),
            width=5,
            height=2,
            command=action
        ).pack(side="left", expand=True, fill="both")

root.mainloop()