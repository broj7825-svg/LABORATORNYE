"""
Лабораторная работа №8, задание 2.
Параметрический график:
x = 6*cos(t) - 4*cos^3(t)
y = 4*sin^3(t)
t ∈ [0; 2π]
"""

import matplotlib.pyplot as plt
import numpy as np

def main():
    t = np.linspace(0, 2 * np.pi, 500)
    x = 6 * np.cos(t) - 4 * np.cos(t)**3
    y = 4 * np.sin(t)**3

    plt.figure(figsize=(6, 6))
    plt.plot(x, y, label='x = 6cos(t) - 4cos³(t), y = 4sin³(t)')
    plt.title("Параметрический график (вариант 9)")
    plt.xlabel("x")
    plt.ylabel("y")
    plt.axhline(0, color='black', linewidth=0.5, linestyle='--')
    plt.axvline(0, color='black', linewidth=0.5, linestyle='--')
    plt.grid(True, linestyle='--', alpha=0.7)
    plt.axis('equal')  # равный масштаб осей
    plt.legend()
    plt.show()

if __name__ == "__main__":
    main()