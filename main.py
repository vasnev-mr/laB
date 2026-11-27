import json
from pathlib import Path
from analysis import validate_todos, completion_counts, top_users, select_tasks


def read_positive_int(prompt):
    while True:
        text = input(prompt)
        try:
            value = int(text)
        except ValueError:
            print("Это не целое число")
            continue
        if value <= 0:
            print("Число должно быть больше нуля")
            continue
        return value


folder = Path(__file__).resolve().parent
source = folder / "todos.json"
leaders_file = folder / "leaders.json"
selected_file = folder / "selected.json"

try:
    with open(source, "r", encoding="utf-8") as file:
        todos = json.load(file)
    validate_todos(todos)
except FileNotFoundError:
    print("Файл todos.json не найден")
except UnicodeError:
    print("Ошибка кодировки todos.json")
except json.JSONDecodeError as error:
    print("Ошибка JSON:", error)
except ValueError as error:
    print("Ошибка структуры:", error)
except OSError as error:
    print("Ошибка доступа:", error)
else:
    counts = completion_counts(todos)
    leaders = top_users(counts)

    print("Количество выполненных задач:", counts)
    print("Лидеры:", leaders)

    leader_tasks = []
    for task in todos:
        if task["userId"] in leaders and task["completed"]:
            leader_tasks.append(task["id"])

    with open(leaders_file, "w", encoding="utf-8") as file:
        json.dump(leader_tasks, file, ensure_ascii=False, indent=2)

    user_id = read_positive_int("Введите user_id: ")
    selected = select_tasks(todos, user_id)

    with open(selected_file, "w", encoding="utf-8") as file:
        json.dump(selected, file, ensure_ascii=False, indent=2)

    print("Выбрано задач:", len(selected))