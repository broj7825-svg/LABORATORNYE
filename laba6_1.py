"""
Лабораторная работа №6, задание 2.
Проверка, являются ли две строки анаграммой (без учёта регистра и пробелов).
"""

import string

def clean_string(s: str) -> str:
    """Приводит к нижнему регистру, удаляет пробелы и знаки препинания."""
    s = s.lower()
    # Оставляем только буквы
    return ''.join(ch for ch in s if ch in string.ascii_lowercase)

def are_anagrams(str1: str, str2: str) -> bool:
    """
    Возвращает True, если строки являются анаграммами.
    Анаграммы - слова, состоящие из одинакового набора букв.
    """
    cleaned1 = clean_string(str1)
    cleaned2 = clean_string(str2)
    # Сравниваем отсортированные списки символов
    return sorted(cleaned1) == sorted(cleaned2)

def main():
    print("Проверка на анаграмму.")
    s1 = input("Введите первую строку: ").strip()
    s2 = input("Введите вторую строку: ").strip()

    if are_anagrams(s1, s2):
        print("Строки являются анаграммами.")
    else:
        print("Строки НЕ являются анаграммами.")

if __name__ == "__main__":
    main()