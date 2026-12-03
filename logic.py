def validate_records(records):
    if type(records) is not list:
        raise ValueError("Корень должен быть списком")

    seen_ids = set()

    for index, record in enumerate(records):
        if type(record) is not dict:
            raise ValueError("Запись " + str(index) + ": должна быть словарём")

        for key in ["id", "title", "category", "amount", "completed"]:
            if key not in record:
                raise ValueError("Запись " + str(index) + ": нет поля " + key)

        if type(record["id"]) is not int or record["id"] <= 0:
            raise ValueError("Запись " + str(index) + ": id должно быть положительным целым")
        if record["id"] in seen_ids:
            raise ValueError("Запись " + str(index) + ": повторяется id")
        seen_ids.add(record["id"])

        if type(record["title"]) is not str or record["title"].strip() == "":
            raise ValueError("Запись " + str(index) + ": title пустое")
        if type(record["category"]) is not str or record["category"].strip() == "":
            raise ValueError("Запись " + str(index) + ": category пустое")

        if type(record["amount"]) is not int or record["amount"] < 0:
            raise ValueError("Запись " + str(index) + ": amount должно быть целым >= 0")

        if type(record["completed"]) is not bool:
            raise ValueError("Запись " + str(index) + ": completed должно быть True или False")

    return True


def add_record(records, title, category, amount):
    title = title.strip()
    category = category.strip()
    if title == "":
        raise ValueError("Название не должно быть пустым")
    if category == "":
        raise ValueError("Категория не должна быть пустой")
    if type(amount) is not int or amount < 0:
        raise ValueError("Количество должно быть целым >= 0")

    if len(records) == 0:
        new_id = 1
    else:
        max_id = records[0]["id"]
        for record in records:
            if record["id"] > max_id:
                max_id = record["id"]
        new_id = max_id + 1

    record = {
        "id": new_id,
        "title": title,
        "category": category,
        "amount": amount,
        "completed": False,
    }
    records.append(record)
    return record


def find_records(records, query):
    query = query.strip().lower()
    if query == "":
        raise ValueError("Поисковый запрос не должен быть пустым")

    result = []
    for record in records:
        if query in record["title"].lower():
            result.append(record)
    return result


def set_completed(records, record_id, completed):
    for record in records:
        if record["id"] == record_id:
            record["completed"] = completed
            return True
    return False


def delete_record(records, record_id):
    for index in range(len(records)):
        if records[index]["id"] == record_id:
            records.pop(index)
            return True
    return False


def statistics(records):
    total = len(records)
    done = 0
    not_done = 0
    amount_sum = 0
    by_category = {}

    for record in records:
        if record["completed"]:
            done = done + 1
        else:
            not_done = not_done + 1

        amount_sum = amount_sum + record["amount"]

        cat = record["category"].strip()
        if cat not in by_category:
            by_category[cat] = 0
        by_category[cat] = by_category[cat] + record["amount"]

    return {
        "total": total,
        "done": done,
        "not_done": not_done,
        "amount_sum": amount_sum,
        "by_category": by_category,
    }