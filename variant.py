records = [
    {"title": "Борщ", "category": "суп", "amount": 4},
    {"title": "Оливье", "category": "салат", "amount": 6},
    {"title": "Щи", "category": "суп", "amount": 3},
    {"title": "Цезарь", "category": "салат", "amount": 2},
    {"title": "Компот", "category": "напиток", "amount": 8},
    {"title": "Пюре", "category": "гарнир", "amount": 5},
]


def totals_by_category(records):
    totals = {}
    for record in records:
        cat = record["category"]
        totals[cat] = totals.get(cat, 0) + record["amount"]
    return totals


def titles_in_category(records, category):
    titles = []
    for record in records:
        if record["category"] == category:
            titles.append(record["title"])
    return titles


totals = totals_by_category(records)
for cat in sorted(totals):
    print(cat, ":", totals[cat])

user_cat = input("Введите категорию: ")
print(titles_in_category(records, user_cat))