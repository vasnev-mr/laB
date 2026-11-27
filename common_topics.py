def common_topics(first, second):
    a = set(first)
    b = set(second)
    return sorted(a & b)


def all_topics(first, second):
    a = set(first)
    b = set(second)
    return sorted(a | b)


first = input("Первый список тем (через запятую): ").split(",")
second = input("Второй список тем (через запятую): ").split(",")

first = [x.strip() for x in first]
second = [x.strip() for x in second]

print("Общие темы:", common_topics(first, second))
print("Все темы:", all_topics(first, second))