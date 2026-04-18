import tkinter as tk

# إنشاء النافذة
root = tk.Tk()
root.title("آلة حاسبة")
root.geometry("300x400")
root.resizable(False, False)

# متغير لتخزين العمليات
expression = ""

# دالة لإضافة الأزرار
def press(num):
    global expression
    expression += str(num)
    equation.set(expression)

# دالة الحساب
def equal():
    global expression
    try:
        result = str(eval(expression))
        equation.set(result)
        expression = result
    except:
        equation.set("خطأ")
        expression = ""

# دالة المسح
def clear():
    global expression
    expression = ""
    equation.set("")

# شاشة العرض
equation = tk.StringVar()
entry = tk.Entry(root, textvariable=equation, font=("Arial", 20), bd=10, relief="ridge", justify="right")
entry.pack(fill="both", ipadx=8, ipady=15, padx=10, pady=10)

# إطار الأزرار
frame = tk.Frame(root)
frame.pack()

# الأزرار
buttons = [
    ('7', '8', '9', '/'),
    ('4', '5', '6', '*'),
    ('1', '2', '3', '-'),
    ('0', '.', '=', '+')
]

for row in buttons:
    row_frame = tk.Frame(frame)
    row_frame.pack(expand=True, fill="both")
    for btn in row:
        if btn == "=":
            action = equal
        else:
            action = lambda x=btn: press(x)

        tk.Button(
            row_frame,
            text=btn,
            font=("Arial", 16),
            command=action,
            height=2,
            width=5
        ).pack(side="left", expand=True, fill="both")

# زر المسح
tk.Button(root, text="C", font=("Arial", 16), command=clear, bg="red", fg="white").pack(fill="both", padx=10, pady=5)

# تشغيل البرنامج
root.mainloop()