"""
Лабораторная работа №4. Вариант 9.
Тема: Структуры (массивы и списки).

Задания:
1. Учёт финансов по статьям затрат: "На отпуск", "Хобби", "Обеды на работе".
2. Управление очередью заказов ресторана.
3. Демонстрация методов: array.pop(i) и list.reverse().
   Контрольные вопросы в комментариях.
"""

from array import array

# ==================== ЗАДАНИЕ 1 ====================

def finance_manager():
    """
    Программа учёта расходов по трём категориям.
    Пользователь вводит суммы ежедневных трат, в конце выводятся итоги.
    """
    categories = ["На отпуск", "Хобби", "Обеды на работе"]
    expenses = {cat: 0.0 for cat in categories}
    total = 0.0

    print("=== Учёт расходов ===")
    print("Статьи затрат:")
    for i, cat in enumerate(categories, 1):
        print(f"{i}. {cat}")
    print("Вводите номер категории и сумму. Для завершения введите 'стоп'.")

    while True:
        choice = input("\nНомер категории или 'стоп': ").strip()
        if choice.lower() == 'стоп':
            break
        if not choice.isdigit():
            print("Введите цифру.")
            continue
        idx = int(choice) - 1
        if idx < 0 or idx >= len(categories):
            print("Неверный номер категории.")
            continue

        amount_str = input("Сумма: ").strip()
        try:
            amount = float(amount_str)
            if amount <= 0:
                print("Сумма должна быть положительной.")
                continue
        except ValueError:
            print("Введите число.")
            continue

        cat = categories[idx]
        expenses[cat] += amount
        total += amount
        print(f"Добавлено {amount:.2f} руб. в '{cat}'.")

    print("\n=== Итоги за месяц ===")
    for cat, summa in expenses.items():
        print(f"{cat}: {summa:.2f} руб.")
    print(f"Общая сумма: {total:.2f} руб.")


# ==================== ЗАДАНИЕ 2 ====================

class OrderQueue:
    """Очередь заказов ресторана (FIFO)."""

    def __init__(self):
        self.orders = []

    def add_order(self, order):
        """Официант добавляет заказ в конец очереди."""
        if not order:
            print("Название заказа не может быть пустым.")
            return
        self.orders.append(order)
        print(f"Заказ '{order}' добавлен в очередь.")

    def cook_order(self):
        """Повар берёт первый заказ из очереди."""
        if not self.orders:
            print("Очередь заказов пуста.")
            return None
        order = self.orders.pop(0)
        print(f"Повар начал готовить: '{order}'")
        return order

    def remove_order(self, order_name):
        """Официант удаляет произвольный заказ по названию."""
        if order_name in self.orders:
            self.orders.remove(order_name)
            print(f"Заказ '{order_name}' удалён официантом.")
        else:
            print(f"Заказ '{order_name}' не найден в очереди.")

    def show_orders(self):
        """Вывод текущей очереди заказов."""
        if not self.orders:
            print("Очередь заказов пуста.")
        else:
            print("Текущая очередь заказов:")
            for i, order in enumerate(self.orders, 1):
                print(f"  {i}. {order}")


def restaurant_queue():
    """Интерактивное меню управления очередью заказов."""
    queue = OrderQueue()
    print("\n=== Система заказов ресторана ===")
    while True:
        print("\nДоступные команды:")
        print("1 - Добавить заказ (официант)")
        print("2 - Повар берёт первый заказ")
        print("3 - Официант удаляет заказ")
        print("4 - Показать очередь заказов")
        print("5 - Выход")

        cmd = input("Ваш выбор: ").strip()
        if cmd == "1":
            name = input("Название заказа: ").strip()
            queue.add_order(name)
        elif cmd == "2":
            queue.cook_order()
        elif cmd == "3":
            name = input("Название удаляемого заказа: ").strip()
            queue.remove_order(name)
        elif cmd == "4":
            queue.show_orders()
        elif cmd == "5":
            print("Выход из системы заказов.")
            break
        else:
            print("Неверная команда, попробуйте снова.")


# ==================== ЗАДАНИЕ 3 ====================

def demo_methods():
    """
    Демонстрация методов согласно варианту 9:
    - array.pop(i) для модуля array
    - list.reverse() для встроенного списка
    """
    print("\n=== Демонстрация методов array и list ===")

    # 1. Метод pop(i) для array
    print("\n--- Метод pop(i) для array('i') ---")
    arr = array('i', [100, 200, 300, 400, 500])
    print("Исходный массив:", arr.tolist())

    removed = arr.pop(2)   # удаляем элемент с индексом 2 (значение 300)
    print(f"Удалён элемент с индексом 2: {removed}")
    print("Массив после pop(2):", arr.tolist())

    removed = arr.pop()    # без аргумента удаляет последний элемент
    print(f"Удалён последний элемент: {removed}")
    print("Массив после pop():", arr.tolist())

    # 2. Метод reverse() для списка
    print("\n--- Метод reverse() для list ---")
    lst = [1, 2, 3, 4, 5]
    print("Исходный список:", lst)

    lst.reverse()
    print("Список после reverse():", lst)

    lst.reverse()
    print("Список после повторного reverse():", lst)

    # Контрольные вопросы (ответы)
    print("\n=== Контрольные вопросы ===")
    print("1. Что такое массив?")
    print("   Массив — это структура данных, хранящая элементы одного типа")
    print("   в последовательных ячейках памяти, доступ к которым осуществляется по индексу.")
    print("2. Когда лучше использовать массив?")
    print("   Когда важна производительность и компактное хранение однотипных данных,")
    print("   например, при численных расчётах или обработке больших объёмов чисел.")
    print("3. Что такое список?")
    print("   Список (list) в Python — упорядоченная изменяемая коллекция,")
    print("   которая может содержать объекты произвольных типов.")
    print("4. Когда лучше использовать список?")
    print("   Когда требуется гибкость: хранение разнородных данных, частое")
    print("   добавление/удаление элементов, использование встроенных методов списка.")


# ==================== ГЛАВНОЕ МЕНЮ ====================

def main():
    print("Лабораторная работа №4. Вариант 9.")
    print("Выберите задание:")
    print("1 - Учёт финансов")
    print("2 - Очередь заказов ресторана")
    print("3 - Демонстрация методов array/list и контрольные вопросы")

    choice = input("Введите номер задания (1/2/3): ").strip()

    if choice == "1":
        finance_manager()
    elif choice == "2":
        restaurant_queue()
    elif choice == "3":
        demo_methods()
    else:
        print("Неверный выбор. Запустите программу снова.")


if __name__ == "__main__":
    main()