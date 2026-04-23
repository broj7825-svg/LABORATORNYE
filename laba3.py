"""
Лабораторная работа №3.
Вариант 9: N = 6000, K = 300.
Оценка времени медленного (линейного) и быстрого (бинарного) поиска
в отсортированном списке имён.
"""

import time
import random
import string

def generate_names(n):
    """Генерирует список из n случайных имён длиной 5 символов."""
    names = []
    for _ in range(n):
        name = ''.join(random.choices(string.ascii_lowercase, k=5))
        names.append(name)
    return sorted(names)

def linear_search(arr, target):
    """Линейный поиск: возвращает индекс или -1, считает количество сравнений."""
    comparisons = 0
    for i, item in enumerate(arr):
        comparisons += 1
        if item == target:
            return i, comparisons
    return -1, comparisons

def binary_search(arr, target):
    """Бинарный поиск: возвращает индекс или -1, считает количество сравнений."""
    low = 0
    high = len(arr) - 1
    comparisons = 0
    while low <= high:
        mid = (low + high) // 2
        comparisons += 1
        if arr[mid] == target:
            return mid, comparisons
        elif arr[mid] < target:
            low = mid + 1
        else:
            high = mid - 1
    return -1, comparisons

def main():
    N = 6000
    K = 300

    # Генерация исходного списка
    names = generate_names(N)
    # Выбираем случайное имя для поиска (худший случай - последний элемент)
    target_worst = names[-1]   # худший случай для линейного поиска
    # Для бинарного худший случай - элемент, который находится на максимальной глубине,
    # но практически любой элемент даёт log2(N) сравнений.

    # Измеряем линейный поиск
    start = time.perf_counter()
    idx_lin, comp_lin = linear_search(names, target_worst)
    end = time.perf_counter()
    time_lin = end - start

    # Измеряем бинарный поиск
    start = time.perf_counter()
    idx_bin, comp_bin = binary_search(names, target_worst)
    end = time.perf_counter()
    time_bin = end - start

    print(f"Исходный список N = {N}")
    print(f"Линейный поиск: найдено на индексе {idx_lin}, сравнений: {comp_lin}, время: {time_lin:.6f} сек")
    print(f"Бинарный поиск: найдено на индексе {idx_bin}, сравнений: {comp_bin}, время: {time_bin:.6f} сек")

    # Увеличиваем размер списка в K раз
    N2 = N * K
    names2 = generate_names(N2)
    target_worst2 = names2[-1]

    start = time.perf_counter()
    idx_lin2, comp_lin2 = linear_search(names2, target_worst2)
    end = time.perf_counter()
    time_lin2 = end - start

    start = time.perf_counter()
    idx_bin2, comp_bin2 = binary_search(names2, target_worst2)
    end = time.perf_counter()
    time_bin2 = end - start

    print(f"\nУвеличенный список N = {N2} (в {K} раз больше)")
    print(f"Линейный поиск: сравнений: {comp_lin2}, время: {time_lin2:.6f} сек")
    print(f"Бинарный поиск: сравнений: {comp_bin2}, время: {time_bin2:.6f} сек")

    print("\nАнализ:")
    print(f"Линейный поиск: количество сравнений выросло примерно в {comp_lin2 / comp_lin:.1f} раз.")
    print("Бинарный поиск: количество сравнений увеличилось незначительно, т.к. сложность O(log N).")
    print("Эффективность бинарного поиска по сравнению с линейным значительно выше при больших N.")

if __name__ == "__main__":
    main()