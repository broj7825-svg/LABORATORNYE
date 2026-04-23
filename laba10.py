"""
Лабораторная работа №10.
Вариант 9: попеременное рисование серого эллипса и цветного эллипса.
Фигуры сменяются каждые 100 мс.
"""

import tkinter as tk
import random

class ShapeSwitcher:
    def __init__(self, root):
        self.root = root
        self.canvas = tk.Canvas(root, width=400, height=400, bg='white')
        self.canvas.pack()
        self.state = 0  # 0 - серый эллипс, 1 - цветной эллипс
        self.update_shape()

    def update_shape(self):
        self.canvas.delete("all")
        if self.state == 0:
            # Серый эллипс
            self.canvas.create_oval(50, 50, 350, 300, fill='gray', outline='black', width=2)
        else:
            # Цветной эллипс (случайный цвет)
            color = random.choice(['red', 'green', 'blue', 'yellow', 'cyan', 'magenta', 'orange'])
            self.canvas.create_oval(50, 50, 350, 300, fill=color, outline='black', width=2)
        self.state = 1 - self.state
        self.root.after(100, self.update_shape)  # повтор через 100 мс

def main():
    root = tk.Tk()
    root.title("Lab10 - вариант 9 (эллипсы)")
    root.geometry("400x400")
    root.resizable(False, False)
    app = ShapeSwitcher(root)
    root.mainloop()

if __name__ == "__main__":
    main()