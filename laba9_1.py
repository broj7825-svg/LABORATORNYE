"""
Лабораторная работа №9, задание 2.
Таблица радиусов, диаметров и периметров (длин окружностей) для 10 окружностей.
"""

import pandas as pd
import math

def main():
    # 10 произвольных радиусов
    radii = [1.0, 2.5, 3.0, 4.2, 5.0, 6.7, 7.0, 8.3, 9.0, 10.0]
    diameters = [2 * r for r in radii]
    circumferences = [2 * math.pi * r for r in radii]

    data = {
        'Радиус': radii,
        'Диаметр': diameters,
        'Длина окружности': circumferences
    }
    df = pd.DataFrame(data)
    # Округлим до двух знаков для читаемости
    df = df.round(2)

    # Вывод таблицы через pandas
    print("Таблица параметров окружностей:")
    print(df.to_string(index=False))

if __name__ == "__main__":
    main()