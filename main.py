from pathlib import Path
from logic import validate_records, add_record, find_records, set_completed, delete_record, statistics
from storage import load_records, save_records


def read_int(prompt):
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Это не целое число")
            continue
        if value < 0:
            print("Число должно быть не меньше нуля")
            continue
        return value


def read_nonempty(prompt):
    while True:
        text = input(prompt).strip()
        if text == "":
            print("Строка не должна быть пустой")
            continue
        return text


def show_records(records):
    if len(records) == 0:
        print("Нет записей")
        return
    for record in sorted(records, key=lambda r: r["id"]):
        if record["completed"]:
            status = "выполнено"
        else:
            status = "не выполнено"
        print(record["id"], "|", record["title"], "|", record["category"], "|", record["amount"], "порций |", status)


def show_statistics(records):
    stats = statistics(records)
    print("Всего записей:", stats["total"])
    print("Выполнено:", stats["done"])
    print("Не выполнено:", stats["not_done"])
    print("Сумма порций:", stats["amount_sum"])
    print("По категориям:")
    for cat in sorted(stats["by_category"]):
        print(" ", cat, ":", stats["by_category"][cat])


def main():
    folder = Path(__file__).resolve().parent
    data_file = folder / "data.json"

    if data_file.exists():
        try:
            records = load_records(data_file)
            validate_records(records)
        except Exception as error:
            print("Ошибка данных:", error)
            return
    else:
        records = []
        print("Файл data.json не найден, начинаем с пустого списка")

    while True:
        print()
        print("1. Показать записи")
        print("2. Добавить запись")
        print("3. Найти записи")
        print("4. Изменить статус")
        print("5. Удалить запись")
        print("6. Показать статистику")
        print("7. Сохранить данные")
        print("8. Выйти")
        command = input("Выберите команду: ").strip()

        if command == "1":
            show_records(records)

        elif command == "2":
            title = read_nonempty("Название: ")
            category = read_nonempty("Категория: ")
            amount = read_int("Количество порций: ")
            record = add_record(records, title, category, amount)
            print("Добавлена запись с ID", record["id"])

        elif command == "3":
            query = input("Подстрока названия: ").strip()
            if query == "":
                print("Поисковый запрос не должен быть пустым")
                continue
            found = find_records(records, query)
            if len(found) == 0:
                print("Ничего не найдено")
            else:
                for record in found:
                    print(record["id"], "|", record["title"], "|", record["category"], "|", record["amount"], "порций")

        elif command == "4":
            record_id = read_int("ID записи: ")
            answer = input("Отметить как выполнено? (да/нет): ").strip().lower()
            if answer == "да":
                completed = True
            elif answer == "нет":
                completed = False
            else:
                print("Неизвестный ответ")
                continue
            if set_completed(records, record_id, completed):
                print("Статус изменён")
            else:
                print("Запись с таким ID не найдена")

        elif command == "5":
            record_id = read_int("ID записи для удаления: ")
            answer = input("Удалить? (да/нет): ").strip().lower()
            if answer == "да":
                if delete_record(records, record_id):
                    print("Удалено")
                else:
                    print("Запись с таким ID не найдена")
            else:
                print("Удаление отменено")

        elif command == "6":
            show_statistics(records)

        elif command == "7":
            try:
                save_records(data_file, records)
                print("Данные сохранены")
            except OSError as error:
                print("Ошибка сохранения:", error)

        elif command == "8":
            while True:
                answer = input("Сохранить перед выходом? (да/нет): ").strip().lower()
                if answer == "да":
                    try:
                        save_records(data_file, records)
                        print("Данные сохранены, выход")
                    except OSError as error:
                        print("Ошибка сохранения:", error)
                        continue
                    return
                elif answer == "нет":
                    print("Выход без сохранения")
                    return
                else:
                    print("Ответьте да или нет")

        else:
            print("Неизвестная команда")


if __name__ == "__main__":
    main()