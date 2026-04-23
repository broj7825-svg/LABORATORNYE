"""
Лабораторная работа №6, задание 1.
Шифр кодового слова (running key cipher).
Работает только с английским алфавитом (A-Z).
"""

import string

ALPHABET = string.ascii_uppercase
ALPHABET_SIZE = len(ALPHABET)

def validate_message(message: str) -> bool:
    """Проверяет, что сообщение содержит только буквы A-Z (можно пробелы, но они игнорируются)."""
    for ch in message.upper():
        if ch not in ALPHABET and ch != ' ':
            return False
    return True

def prepare_text(text: str) -> str:
    """Приводит текст к верхнему регистру и удаляет пробелы."""
    return ''.join(ch for ch in text.upper() if ch in ALPHABET)

def encrypt(plaintext: str, keyword: str) -> str:
    """
    Шифрование методом кодового слова (сложение по модулю 26).
    plaintext: открытый текст (только A-Z)
    keyword: ключевое слово (повторяется до длины текста)
    """
    plain_clean = prepare_text(plaintext)
    key_clean = prepare_text(keyword)
    if not key_clean:
        raise ValueError("Ключевое слово не может быть пустым.")
    ciphertext = []
    key_len = len(key_clean)
    for i, p_char in enumerate(plain_clean):
        p_idx = ALPHABET.index(p_char)
        k_idx = ALPHABET.index(key_clean[i % key_len])
        c_idx = (p_idx + k_idx) % ALPHABET_SIZE
        ciphertext.append(ALPHABET[c_idx])
    return ''.join(ciphertext)

def decrypt(ciphertext: str, keyword: str) -> str:
    """
    Дешифрование методом кодового слова (вычитание по модулю 26).
    """
    cipher_clean = prepare_text(ciphertext)
    key_clean = prepare_text(keyword)
    if not key_clean:
        raise ValueError("Ключевое слово не может быть пустым.")
    plaintext = []
    key_len = len(key_clean)
    for i, c_char in enumerate(cipher_clean):
        c_idx = ALPHABET.index(c_char)
        k_idx = ALPHABET.index(key_clean[i % key_len])
        p_idx = (c_idx - k_idx) % ALPHABET_SIZE
        plaintext.append(ALPHABET[p_idx])
    return ''.join(plaintext)

def main():
    print("Шифр кодового слова (только английские буквы A-Z).")
    action = input("Выберите действие (e - encrypt, d - decrypt): ").strip().lower()
    if action not in ('e', 'd'):
        print("Неверное действие.")
        return

    text = input("Введите текст: ").strip()
    keyword = input("Введите ключевое слово: ").strip()

    if not validate_message(text) or not validate_message(keyword):
        print("Ошибка: текст и ключ должны содержать только буквы A-Z (пробелы игнорируются).")
        return

    if action == 'e':
        result = encrypt(text, keyword)
        print(f"Зашифрованный текст: {result}")
    else:
        result = decrypt(text, keyword)
        print(f"Расшифрованный текст: {result}")

if __name__ == "__main__":
    main()