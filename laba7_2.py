"""
Лабораторная работа №7, задание 2.
Валидация ввода для программы управления очередью заказов ресторана.
"""

class OrderQueue:
    def __init__(self):
        self.orders = []

    def add_order(self, order):
        if not order or not isinstance(order, str):
            raise ValueError("Название заказа должно быть непустой строкой.")
        if len(order) > 50:
            raise ValueError("Название заказа слишком длинное (макс. 50 символов).")
        self.orders.append(order)
        print(f"Заказ '{order}' добавлен.")

    def cook_order(self):
        if not self.orders:
            print("Очередь пуста.")
            return None
        order = self.orders.pop(0)
        print(f"Повар начал готовить: '{order}'")
        return order

    def remove_order_by_waiter(self, order):
        if order in self.orders:
            self.orders.remove(order)
            print(f"Официант удалил заказ '{order}'.")
        else:
            print(f"Заказ '{order}' не найден.")

    def show_orders(self):
        if not self.orders:
            print("Очередь пуста.")
        else:
            print("Текущая очередь заказов:")
            for i, order in enumerate(self.orders, 1):
                print(f"{i}. {order}")

def get_valid_order_name(prompt: str) -> str:
    """Запрашивает ввод, проверяет непустоту и длину."""
    while True:
        s = input(prompt).strip()
        if not s:
            print("Название не может быть пустым.")
            continue
        if len(s) > 50:
            print("Название слишком длинное (макс. 50 символов).")
            continue
        return s

def run_restaurant():
    queue = OrderQueue()
    while True:
        print("\nМеню:")
        print("1. Добавить заказ (официант)")
        print("2. Повар берёт заказ")
        print("3. Официант удаляет заказ")
        print("4. Показать очередь")
        print("5. Выход")
        choice = input("Выберите действие: ").strip()
        if choice == '1':
            order = get_valid_order_name("Введите название заказа: ")
            try:
                queue.add_order(order)
            except ValueError as e:
                print(f"Ошибка: {e}")
        elif choice == '2':
            queue.cook_order()
        elif choice == '3':
            order = get_valid_order_name("Введите название заказа для удаления: ")
            queue.remove_order_by_waiter(order)
        elif choice == '4':
            queue.show_orders()
        elif choice == '5':
            break
        else:
            print("Неверный ввод. Выберите 1-5.")

if __name__ == "__main__":
    run_restaurant()