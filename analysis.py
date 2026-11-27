def validate_todos(data):
    if type(data) is not list:
        raise ValueError("Корень должен быть списком")

    seen_ids = set()

    for index, record in enumerate(data):
        if type(record) is not dict:
            raise ValueError("Запись " + str(index) + ": должна быть словарём")

        if "id" not in record:
            raise ValueError("Запись " + str(index) + ": нет поля id")
        if type(record["id"]) is not int or record["id"] <= 0:
            raise ValueError("Запись " + str(index) + ": id должно быть положительным целым")
        if record["id"] in seen_ids:
            raise ValueError("Запись " + str(index) + ": повторяется id")
        seen_ids.add(record["id"])

        if "userId" not in record:
            raise ValueError("Запись " + str(index) + ": нет поля userId")
        if type(record["userId"]) is not int or record["userId"] <= 0:
            raise ValueError("Запись " + str(index) + ": userId должно быть положительным целым")

        if "title" not in record:
            raise ValueError("Запись " + str(index) + ": нет поля title")
        if type(record["title"]) is not str or record["title"] == "":
            raise ValueError("Запись " + str(index) + ": title должно быть непустой строкой")

        if "completed" not in record:
            raise ValueError("Запись " + str(index) + ": нет поля completed")
        if type(record["completed"]) is not bool:
            raise ValueError("Запись " + str(index) + ": completed должно быть True или False")

    return True


def completion_counts(todos):
    counts = {}
    for task in todos:
        user = task["userId"]
        if user not in counts:
            counts[user] = 0
        if task["completed"]:
            counts[user] = counts[user] + 1
    return counts


def top_users(counts):
    if len(counts) == 0:
        return []

    max_count = 0
    for user in counts:
        if counts[user] > max_count:
            max_count = counts[user]

    if max_count == 0:
        return []

    leaders = []
    for user in counts:
        if counts[user] == max_count:
            leaders.append(user)

    return sorted(leaders)


def select_tasks(todos, user_id, parameter=None):
    result = []
    for task in todos:
        if task["userId"] != user_id:
            continue
        if task["id"] % 2 == 0:
            result.append(task)
    return result