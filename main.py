import tkinter as tk
from tkinter import messagebox

# Membuat jendela utama
root = tk.Tk()
root.title("Kalkulator GUI")
root.geometry("320x450")
root.config(bg="#f8f8f8")

# Variabel global untuk ekspresi
expression = tk.StringVar()

# Fungsi tombol angka/operator
def press(key):
    current = expression.get()
    expression.set(current + str(key))

# Fungsi menghitung hasil
def calculate():
    try:
        result = str(eval(expression.get()))
        expression.set(result)
    except Exception as e:
        messagebox.showerror("Error", "Input tidak valid!")
        expression.set("")

# Fungsi hapus semua
def clear():
    expression.set("")

# Frame untuk entry
entry_frame = tk.Frame(root, bg="#f8f8f8")
entry_frame.pack(pady=15)

entry = tk.Entry(entry_frame, textvariable=expression, font=("Arial", 24), bd=8, insertwidth=2, width=15, borderwidth=4, relief="ridge", justify="right")
entry.pack()

# Frame tombol
btn_frame = tk.Frame(root, bg="#f8f8f8")
btn_frame.pack()

# Layout tombol
buttons = [
    ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
    ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
    ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
    ('0', 4, 0), ('.', 4, 1), ('+', 4, 2), ('=', 4, 3)
]

for (text, row, col) in buttons:
    if text == "=":
        tk.Button(btn_frame, text=text, font=("Arial", 18), bg="#4CAF50", fg="white", width=5, height=2,
                  command=calculate).grid(row=row, column=col, padx=3, pady=3)
    else:
        tk.Button(btn_frame, text=text, font=("Arial", 18), bg="#e0e0e0", width=5, height=2,
                  command=lambda t=text: press(t)).grid(row=row, column=col, padx=3, pady=3)

# Tombol clear
tk.Button(root, text="C", font=("Arial", 18), bg="#f44336", fg="white", width=22, height=2,
          command=clear).pack(pady=10)

root.mainloop()
