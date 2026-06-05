from tkinter import *

root = Tk()
root.title("Калькулятор")
root.geometry("360x320")
root.configure(bg="#DFF3FF")

entry = Entry(
    root,
    font=("Arial", 22),
    justify="right",
    bg="white",
    fg="#1E3A5F",
    bd=3
)
entry.pack(fill="x", padx=10, pady=10)


def add(symbol):
    entry.insert(END, symbol)


def clear():
    entry.delete(0, END)


def result():
    try:
        answer = eval(entry.get())
        entry.delete(0, END)
        entry.insert(0, answer)
    except:
        entry.delete(0, END)
        entry.insert(0, "Ошибка")


btn_style = {
    "font": ("Arial", 16, "bold"),
    "bg": "#A9D6F5",
    "fg": "#1E3A5F",
    "activebackground": "#7CC4F5",
    "activeforeground": "#1E3A5F",
    "width": 5,
    "height": 2,
    "bd": 0
}

rows = [
    ["7", "8", "9", "/"],
    ["4", "5", "6", "*"],
    ["1", "2", "3", "-"],
    ["0", ".", "=", "+"]
]

for row in rows:
    frame = Frame(root, bg="#DFF3FF")
    frame.pack(pady=3)

    for btn in row:
        if btn == "=":
            Button(
                frame,
                text=btn,
                command=result,
                **btn_style
            ).pack(side=LEFT, padx=3)
        else:
            Button(
                frame,
                text=btn,
                command=lambda x=btn: add(x),
                **btn_style
            ).pack(side=LEFT, padx=3)

Button(
    root,
    text="Очистить",
    font=("Arial", 14, "bold"),
    bg="#85C1E9",
    fg="#1E3A5F",
    activebackground="#5DADE2",
    activeforeground="#1E3A5F",
    bd=0,
    command=clear
).pack(fill="x", padx=20, pady=15)

root.mainloop()