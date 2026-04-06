# Задание 2 Менеджер задач с сохранением
import json
import os

TASKS_FILE = "tasks.json"


def load_tasks():
    if not os.path.exists(TASKS_FILE):
        return []
    try:
        with open(TASKS_FILE, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Ошибка при загрузке задач: {e}. Начинаем с пустого списка.")
        return []


def save_tasks(tasks):
    try:
        with open(TASKS_FILE, 'w', encoding='utf-8') as file:
            json.dump(tasks, file, ensure_ascii=False, indent=4)
    except IOError as e:
        print(f"Ошибка при сохранении задач: {e}")


def add_task(tasks):
    title = input("Введите название задачи: ").strip()
    if not title:
        print("Название не может быть пустым.")
        return
    description = input("Введите описание задачи: ").strip()

    new_id = max([task["id"] for task in tasks], default=0) + 1
    tasks.append({
        "id": new_id,
        "title": title,
        "description": description,
        "completed": False
    })
    save_tasks(tasks)
    print(f"Задача добавлена с ID {new_id}.")


def show_tasks(tasks):
    if not tasks:
        print("Список задач пуст.")
        return
    print("\nСписок задач:")
    for task in tasks:
        status = "✓" if task["completed"] else "✗"
        print(f"[{status}] {task['id']}. {task['title']}")
        print(f"    Описание: {task['description']}")


def complete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Введите ID задачи для отметки как выполненной: "))
    except ValueError:
        print("Некорректный ввод.")
        return

    for task in tasks:
        if task["id"] == task_id:
            if task["completed"]:
                print("Задача уже отмечена как выполненная.")
            else:
                task["completed"] = True
                save_tasks(tasks)
                print(f"Задача '{task['title']}' отмечена как выполненная.")
            return
    print(f"Задача с ID {task_id} не найдена.")


def delete_task(tasks):
    show_tasks(tasks)
    if not tasks:
        return
    try:
        task_id = int(input("Введите ID задачи для удаления: "))
    except ValueError:
        print("Некорректный ввод.")
        return

    for i, task in enumerate(tasks):
        if task["id"] == task_id:
            confirm = input(f"Вы уверены, что хотите удалить задачу '{task['title']}'? (да/нет): ").strip().lower()
            if confirm in ('да', 'yes', 'y'):
                tasks.pop(i)
                save_tasks(tasks)
                print("Задача удалена.")
            else:
                print("Удаление отменено.")
            return
    print(f"Задача с ID {task_id} не найдена.")


def main():
    tasks = load_tasks()
    while True:
        print("\nМенеджер задач")
        print("1. Добавить задачу")
        print("2. Показать все задачи")
        print("3. Отметить задачу как выполненную")
        print("4. Удалить задачу")
        print("5. Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            add_task(tasks)
        elif choice == "2":
            show_tasks(tasks)
        elif choice == "3":
            complete_task(tasks)
        elif choice == "4":
            delete_task(tasks)
        elif choice == "5":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


if __name__ == "__main__":
    main()