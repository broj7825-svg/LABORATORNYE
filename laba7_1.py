"""
Лабораторная работа №7, задание 3.
Добавить генерацию ошибки при некорректных входных данных в функцию проверки анаграммы,
перехват и логирование ошибки.
"""

import string
import logging

# Настройка логирования в файл
logging.basicConfig(filename='anagram_errors.log', level=logging.ERROR,
                    format='%(asctime)s - %(levelname)s - %(message)s')

def clean_string(s: str) -> str:
    """Очистка строки: только буквы, нижний регистр."""
    if not isinstance(s, str):
        raise TypeError("Аргумент должен быть строкой.")
    s = s.lower()
    return ''.join(ch for ch in s if ch in string.ascii_lowercase)

def are_anagrams(str1: str, str2: str) -> bool:
    """
    Проверка на анаграмму. Генерирует ошибку, если строки пусты или некорректны.
    """
    if not str1 or not str2:
        raise ValueError("Обе строки должны быть непустыми.")
    cleaned1 = clean_string(str1)
    cleaned2 = clean_string(str2)
    if not cleaned1 or not cleaned2:
        raise ValueError("Строки должны содержать хотя бы одну букву.")
    return sorted(cleaned1) == sorted(cleaned2)

def main():
    try:
        s1 = input("Введите первую строку: ").strip()
        s2 = input("Введите вторую строку: ").strip()
        result = are_anagrams(s1, s2)
        if result:
            print("Строки являются анаграммами.")
        else:
            print("Строки НЕ являются анаграммами.")
    except (ValueError, TypeError) as e:
        error_msg = f"Ошибка валидации: {e}"
        print(error_msg)
        logging.error(error_msg)
    except Exception as e:
        error_msg = f"Неожиданная ошибка: {e}"
        print(error_msg)
        logging.exception(error_msg)

if __name__ == "__main__":
    main()