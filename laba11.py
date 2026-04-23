"""
Лабораторная работа №11.
Индивидуальное задание: простой калькулятор на tkinter.
Поддерживает базовые операции: +, -, *, /, а также очистку и вычисление.
"""

import tkinter as tk

class Calculator:
    def __init__(self, root):
        self.root = root
        self.root.title("Калькулятор")
        self.root.resizable(False, False)

        self.expression = ""
        self.input_text = tk.StringVar()

        # Поле ввода
        input_frame = tk.Frame(root)
        input_frame.pack(pady=10)
        input_field = tk.Entry(input_frame, textvariable=self.input_text,
                               font=('Arial', 18), justify='right', width=20, state='readonly')
        input_field.pack()

        # Кнопки
        buttons_frame = tk.Frame(root)
        buttons_frame.pack()

        buttons = [
            ('7', 1, 0), ('8', 1, 1), ('9', 1, 2), ('/', 1, 3),
            ('4', 2, 0), ('5', 2, 1), ('6', 2, 2), ('*', 2, 3),
            ('1', 3, 0), ('2', 3, 1), ('3', 3, 2), ('-', 3, 3),
            ('0', 4, 0), ('.', 4, 1), ('C', 4, 2), ('+', 4, 3),
            ('=', 5, 0, 4)
        ]

        for btn in buttons:
            text = btn[0]
            row = btn[1]
            col = btn[2]
            colspan = btn[3] if len(btn) > 3 else 1
            action = lambda x=text: self.on_button_click(x)
            b = tk.Button(buttons_frame, text=text, font=('Arial', 14),
                          width=5, height=2, command=action)
            b.grid(row=row, column=col, columnspan=colspan, padx=3, pady=3)

    def on_button_click(self, char):
        if char == 'C':
            self.expression = ""
            self.input_text.set("")
        elif char == '=':
            try:
                # Вычисление выражения
                result = str(eval(self.expression))
                self.input_text.set(result)
                self.expression = result
            except Exception:
                self.input_text.set("Ошибка")
                self.expression = ""
        else:
            self.expression += char
            self.input_text.set(self.expression)

def main():
    root = tk.Tk()
    app = Calculator(root)
    root.mainloop()

if __name__ == "__main__":
    main()