"""
Лабораторная работа №8, задание 1.
Визуализация сортировки выбором по убыванию.
Массив из 25 случайных чисел 0..20, гистограмма обновляется после каждого обмена,
задержка 0.1 сек.
"""

import matplotlib.pyplot as plt
import random
import time

def selection_sort_desc(arr, ax):
    """Сортировка выбором по убыванию с визуализацией."""
    n = len(arr)
    for i in range(n):
        max_idx = i
        for j in range(i+1, n):
            if arr[j] > arr[max_idx]:
                max_idx = j
        if max_idx != i:
            arr[i], arr[max_idx] = arr[max_idx], arr[i]
            # Обновление графика
            ax.clear()
            ax.bar(range(len(arr)), arr, color='skyblue', edgecolor='black')
            ax.set_title(f"Сортировка выбором (убывание), шаг {i+1}")
            ax.set_xlabel("Индекс")
            ax.set_ylabel("Значение")
            ax.set_ylim(0, 21)
            plt.pause(0.1)  # задержка 0.1 сек
    return arr

def main():
    # Генерация случайного массива
    random.seed(42)  # для воспроизводимости
    arr = [random.randint(0, 20) for _ in range(25)]
    print("Исходный массив:", arr)

    plt.ion()  # интерактивный режим
    fig, ax = plt.subplots(figsize=(10, 6))
    ax.bar(range(len(arr)), arr, color='skyblue', edgecolor='black')
    ax.set_title("Исходный массив")
    ax.set_xlabel("Индекс")
    ax.set_ylabel("Значение")
    ax.set_ylim(0, 21)
    plt.pause(1)

    sorted_arr = selection_sort_desc(arr, ax)

    print("Отсортированный массив:", sorted_arr)
    plt.ioff()
    plt.show()

if __name__ == "__main__":
    main()