"""
Лабораторная работа №9, задание 1.
Считать Excel файл Lab9.xlsx и вывести всю информацию в консоль.
"""

import pandas as pd
import os

def main():
    file_path = 'Lab9.xlsx'
    if not os.path.exists(file_path):
        print(f"Файл {file_path} не найден. Убедитесь, что он находится в текущей папке.")
        return

    # Чтение первого листа
    df = pd.read_excel(file_path, sheet_name=0)  # или sheet_name='Sheet1'
    # Установка опций для отображения всех строк и столбцов
    pd.set_option('display.max_rows', None)
    pd.set_option('display.max_columns', None)
    pd.set_option('display.max_colwidth', None)
    pd.set_option('display.width', None)

    print("Содержимое файла Lab9.xlsx:")
    print(df)

if __name__ == "__main__":
    main()