# Задание 3 Система учёта студентов с валидацией
import json
import os
import csv

STUDENTS_FILE = "students.json"


def load_students():
    if not os.path.exists(STUDENTS_FILE):
        return []
    try:
        with open(STUDENTS_FILE, 'r', encoding='utf-8') as file:
            return json.load(file)
    except (json.JSONDecodeError, IOError) as e:
        print(f"Ошибка при загрузке данных: {e}. Начинаем с пустого списка.")
        return []


def save_students(students):
    try:
        with open(STUDENTS_FILE, 'w', encoding='utf-8') as file:
            json.dump(students, file, ensure_ascii=False, indent=4)
    except IOError as e:
        print(f"Ошибка при сохранении данных: {e}")


def validate_age(age):
    try:
        age_int = int(age)
        return age_int > 16, age_int
    except ValueError:
        return False, None


def validate_grades(grades_str):
    if not grades_str.strip():
        return True, []  # пустой список допустим
    parts = grades_str.split(',')
    grades = []
    for part in parts:
        try:
            grade = int(part.strip())
            if grade < 2 or grade > 5:
                return False, None
            grades.append(grade)
        except ValueError:
            return False, None
    return True, grades


def add_student(students):
    print("\n Добавление студента")

    name = input("Введите имя студента: ").strip()
    if not name:
        print("Ошибка: имя не может быть пустым.")
        return

    age_input = input("Введите возраст (>16): ").strip()
    valid_age, age = validate_age(age_input)
    if not valid_age:
        print("Ошибка: возраст должен быть целым числом больше 16.")
        return

    group = input("Введите группу: ").strip()
    if not group:
        print("Ошибка: группа не может быть пустой.")
        return

    grades_input = input("Введите оценки через запятую (2-5, например: 4,5,3): ").strip()
    valid_grades, grades = validate_grades(grades_input)
    if not valid_grades:
        print("Ошибка: оценки должны быть числами от 2 до 5, разделёнными запятыми.")
        return

    new_id = max([s["id"] for s in students], default=0) + 1
    students.append({
        "id": new_id,
        "name": name,
        "age": age,
        "group": group,
        "grades": grades
    })
    save_students(students)
    print(f"Студент добавлен с ID {new_id}.")


def list_students(students):
    if not students:
        print("\nСписок студентов пуст.")
        return
    print("\n Список студентов")
    for s in students:
        grades_str = ", ".join(map(str, s["grades"])) if s["grades"] else "нет оценок"
        print(f"{s['id']}. {s['name']} | Возраст: {s['age']} | Группа: {s['group']} | Оценки: {grades_str}")


def find_students(students):
    if not students:
        print("\nСписок студентов пуст.")
        return
    query = input("\nВведите имя или группу для поиска: ").strip().lower()
    if not query:
        print("Ошибка: запрос не может быть пустым.")
        return
    found = [s for s in students if query in s["name"].lower() or query in s["group"].lower()]
    if found:
        print("\n Результаты поиска")
        for s in found:
            grades_str = ", ".join(map(str, s["grades"])) if s["grades"] else "нет оценок"
            print(f"{s['id']}. {s['name']} | Группа: {s['group']} | Оценки: {grades_str}")
    else:
        print("Студенты не найдены.")


def average_grade(students):
    if not students:
        print("\nСписок студентов пуст.")
        return
    try:
        sid = int(input("\nВведите ID студента: "))
    except ValueError:
        print("Ошибка: ID должен быть числом.")
        return
    for s in students:
        if s["id"] == sid:
            if not s["grades"]:
                print(f"У студента {s['name']} нет оценок.")
                return
            avg = sum(s["grades"]) / len(s["grades"])
            print(f"Средний балл студента {s['name']}: {avg:.2f}")
            return
    print(f"Студент с ID {sid} не найден.")


def export_to_csv(students):
    if not students:
        print("\nНет данных для экспорта.")
        return
    try:
        with open("students.csv", 'w', newline='', encoding='utf-8') as csvfile:
            writer = csv.writer(csvfile)
            writer.writerow(["ID", "Имя", "Возраст", "Группа", "Оценки"])
            for s in students:
                grades_str = ";".join(map(str, s["grades"])) if s["grades"] else ""
                writer.writerow([s["id"], s["name"], s["age"], s["group"], grades_str])
        print("Данные успешно экспортированы в students.csv")
    except IOError as e:
        print(f"Ошибка при экспорте: {e}")


def main():
    students = load_students()
    while True:
        print("\n Система учёта студентов")
        print("1. Добавить студента")
        print("2. Показать всех студентов")
        print("3. Поиск студента")
        print("4. Средний балл студента")
        print("5. Экспорт в CSV")
        print("6. Выход")
        choice = input("Выберите действие: ").strip()
        if choice == "1":
            add_student(students)
        elif choice == "2":
            list_students(students)
        elif choice == "3":
            find_students(students)
        elif choice == "4":
            average_grade(students)
        elif choice == "5":
            export_to_csv(students)
        elif choice == "6":
            print("Выход из программы.")
            break
        else:
            print("Неверный ввод. Попробуйте снова.")


if __name__ == "__main__":
    main()