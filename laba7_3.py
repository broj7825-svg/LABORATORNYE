"""
Лабораторная работа №7, задание 1.
Валидация набора полей согласно варианту 9:
- Электронная почта (формат: mail@example.ru)
- Пароль (от 8 до 20 символов, хотя бы 1 буква, 1 цифра, 1 спецсимвол)
- Имя (только буквы)
- Название файла (формат example.format)
- Отзыв (строка длиной от 10 до 100 символов)
"""

import re

def validate_email(email: str) -> bool:
    """Простая проверка email: содержит @ и точку после @, только латиница, цифры, точки, @, _."""
    pattern = r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    return re.match(pattern, email) is not None

def validate_password(password: str) -> bool:
    """Пароль: 8-20 символов, минимум 1 буква, 1 цифра, 1 спецсимвол (не буква/цифра)."""
    if not (8 <= len(password) <= 20):
        return False
    has_letter = any(c.isalpha() for c in password)
    has_digit = any(c.isdigit() for c in password)
    has_special = any(not c.isalnum() for c in password)
    return has_letter and has_digit and has_special

def validate_name(name: str) -> bool:
    """Имя: только буквы (русские и английские)."""
    return bool(re.match(r'^[A-Za-zА-Яа-я]+$', name))

def validate_filename(filename: str) -> bool:
    """Имя файла: имя.расширение, оба не пустые, только буквы, цифры, подчёркивания."""
    pattern = r'^[\w\d]+(\.[\w\d]+)+$'
    return re.match(pattern, filename) is not None

def validate_review(review: str) -> bool:
    """Отзыв: длина от 10 до 100 символов."""
    return 10 <= len(review) <= 100

def main():
    print("Введите данные для проверки.")
    email = input("Email: ").strip()
    password = input("Пароль: ").strip()
    name = input("Имя: ").strip()
    filename = input("Название файла (например, file.txt): ").strip()
    review = input("Отзыв: ").strip()

    valid = True
    if not validate_email(email):
        print("Ошибка: неверный формат email.")
        valid = False
    if not validate_password(password):
        print("Ошибка: пароль должен быть 8-20 символов, содержать букву, цифру и спецсимвол.")
        valid = False
    if not validate_name(name):
        print("Ошибка: имя должно содержать только буквы.")
        valid = False
    if not validate_filename(filename):
        print("Ошибка: неверный формат имени файла (должен быть вида name.ext).")
        valid = False
    if not validate_review(review):
        print("Ошибка: отзыв должен быть длиной от 10 до 100 символов.")
        valid = False

    if valid:
        print("Все данные корректны!")

if __name__ == "__main__":
    main()