from table import row_sums, column_sums, diagonal_pattern, transform

rows = int(input("Количество строк: "))
columns = int(input("Количество столбцов: "))

matrix = []
for _ in range(rows):
    row = [int(part) for part in input("Строка таблицы: ").split()]
    while len(row) != columns:
        print("Нужно ровно", columns, "чисел")
        row = [int(part) for part in input("Повторите строку: ").split()]
    matrix.append(row)

print("Суммы строк:", row_sums(matrix))
print("Суммы столбцов:", column_sums(matrix))

size = int(input("Размер диагонального узора: "))
pattern = diagonal_pattern(size)
for line in pattern:
    print(*line)

new_matrix = transform(matrix)
print("Исходная таблица:")
for line in matrix:
    print(*line)
print("Новая таблица:")
for line in new_matrix:
    print(*line)