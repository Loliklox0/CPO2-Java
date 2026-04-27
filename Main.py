tasks = []

while True:
    print("\n--- TO-DO LIST ---")
    print("1. Добавить задачу")
    print("2. Показать задачи")
    print("3. Удалить задачу")
    print("4. Выход")

    choice = input("Выбери действие: ")

    if choice == "1":
        task = input("Введите задачу: ")
        tasks.append(task)
        print("Задача добавлена")

    elif choice == "2":
        if len(tasks) == 0:
            print("Список пуст")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")

    elif choice == "3":
        if len(tasks) == 0:
            print("Список пуст")
        else:
            for i in range(len(tasks)):
                print(f"{i + 1}. {tasks[i]}")
            num = int(input("Введите номер задачи для удаления: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print(f"Удалено: {removed}")
            else:
                print("Неверный номер")

    elif choice == "4":
        print("Выход из программы")
        break

    else:
        print("Неверный ввод")
