import tkinter as tk
import tkinter.messagebox
from tkinter.constants import SUNKEN
import math

win = tk.Tk()
win.title('Scientific Calculator')

frame = tk.Frame(win, bg="skyblue", padx=10)
frame.pack()

entry = tk.Entry(frame, relief=SUNKEN, borderwidth=3, width=35)
entry.grid(row=0, column=0, columnspan=5, ipady=4, pady=5)

# ---------------- Functions ----------------

def click(num):
    entry.insert(tk.END, num)

def clear():
    entry.delete(0, tk.END)

def equal():
    try:
        expression = entry.get()
        result = str(eval(expression))
        entry.delete(0, tk.END)
        entry.insert(0, result)
    except:
        tk.messagebox.showinfo("Error", "Invalid Expression")

def sci_func(func):
    try:
        value = float(entry.get())
        result = func(value)
        entry.delete(0, tk.END)
        entry.insert(0, str(result))
    except:
        tk.messagebox.showinfo("Error", "Invalid Input")

# ---------------- Buttons ----------------

buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3), ('sqrt',1,4),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3), ('^',2,4),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3), ('log',3,4),
    ('0',4,0), ('.',4,1), ('+',4,2), ('sin',4,3), ('cos',4,4),
    ('tan',5,0), ('pi',5,1), ('(',5,2), (')',5,3), ('Clear',5,4)
]

for txt, r, c in buttons:
    if txt == 'sqrt':
        tk.Button(frame, text=txt, width=6,
                  command=lambda: sci_func(math.sqrt)).grid(row=r, column=c, pady=3)
    elif txt == 'log':
        tk.Button(frame, text=txt, width=6,
                  command=lambda: sci_func(math.log10)).grid(row=r, column=c, pady=3)
    elif txt == 'sin':
        tk.Button(frame, text=txt, width=6,
                  command=lambda: sci_func(math.sin)).grid(row=r, column=c, pady=3)
    elif txt == 'cos':
        tk.Button(frame, text=txt, width=6,
                  command=lambda: sci_func(math.cos)).grid(row=r, column=c, pady=3)
    elif txt == 'tan':
        tk.Button(frame, text=txt, width=6,
                  command=lambda: sci_func(math.tan)).grid(row=r, column=c, pady=3)
    elif txt == 'pi':
        tk.Button(frame, text=txt, width=6,
                  command=lambda: click(str(math.pi))).grid(row=r, column=c, pady=3)
    elif txt == '^':
        tk.Button(frame, text=txt, width=6,
                  command=lambda: click('')).grid(row=r, column=c, pady=3)
    elif txt == 'Clear':
        tk.Button(frame, text=txt, width=6,
                  command=clear).grid(row=r, column=c, pady=3)
    else:
        tk.Button(frame, text=txt, width=6,
                  command=lambda t=txt: click(t)).grid(row=r, column=c, pady=3)

# Equal Button
tk.Button(frame, text="=", width=30, command=equal).grid(row=6, column=0, columnspan=5, pady=5)

win.mainloop()