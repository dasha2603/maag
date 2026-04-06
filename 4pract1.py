# Задание 1 Базовый файловый менеджер

import os
import sys

def main():
    filename = input("Введите имя файла: ").strip()

    if not filename:
        print("Имя файла не может быть пустым.")
        return

    try:
        with open(filename, 'a+', encoding='utf-8') as file:
            print(f"\nФайл '{filename}' открыт (создан, если его не было).")

            while True:
                file.seek(0)
                content = file.read()

                print("Текущее содержимое файла:")
                if content:
                    print(content)
                else:
                    print("(файл пуст)")

                line = input("\nВведите строку для добавления (или 'exit' для выхода): ").strip()

                if line.lower() == 'exit':
                    print("Завершение работы.")
                    break

                if line:
                    file.write(line + '\n')
                    file.flush()
                    print(f"\nСтрока добавлена: {line}")
                else:
                    print("Пустая строка не добавлена.")

    except FileNotFoundError:
        print(f"Ошибка: файл '{filename}' не найден.")
    except PermissionError:
        print(f"Ошибка: нет прав доступа к файлу '{filename}'.")
    except UnicodeEncodeError:
        print("Ошибка: проблема с кодировкой. Попробуйте использовать латиницу или проверьте кодировку файла.")
    except UnicodeDecodeError:
        print(
            "Ошибка: не удалось прочитать файл. Возможно, он имеет другую кодировку (попробуйте сохранить файл в UTF-8).")
    except Exception as e:
        print(f"Произошла непредвиденная ошибка: {e}")
    finally:
        print("Программа завершена.")


if __name__ == "__main__":
    main()
