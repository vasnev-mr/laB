def read_matrix(path):
    with open(path, "r", encoding="utf-8") as file:
        lines = file.readlines()

    if len(lines) == 0:
        raise ValueError("Файл пуст")

    header = lines[0].split()
    if len(header) != 2:
        raise ValueError("Строка 1: ожидалось два числа (строки и столбцы)")

    try:
        rows = int(header[0])
        columns = int(header[1])
    except ValueError:
        raise ValueError("Строка 1: размеры должны быть целыми числами")

    if rows <= 0 or columns <= 0:
        raise ValueError("Строка 1: размеры должны быть больше нуля")

    data_lines = lines[1:]
    while len(data_lines) > 0 and data_lines[-1].strip() == "":
        data_lines.pop()

    if len(data_lines) != rows:
        raise ValueError("Ожидалось строк данных: " + str(rows) + ", получено: " + str(len(data_lines)))

    matrix = []
    for i in range(rows):
        line_number = i + 2
        parts = data_lines[i].split()
        if len(parts) != columns:
            raise ValueError("Строка " + str(line_number) + ": ожидалось " + str(columns) + " чисел")
        row = []
        for part in parts:
            try:
                row.append(int(part))
            except ValueError:
                raise ValueError("Строка " + str(line_number) + ": не число: " + part)
        matrix.append(row)

    return matrix


def selected_sum(matrix):
    total = 0
    for row in matrix:
        for value in row:
            if abs(value) > 2:
                total = total + value
    return total