record = {"title": "Python", "hours": 40}
record["hours"] = 60
record["completed"] = False

pair = (record["title"], record["hours"])
name, count = pair

print("Запись:", record)
print("Пара:", name, count)