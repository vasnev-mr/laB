def row_sums(matrix):
    sums = []
    for row in matrix:
        total = 0
        for value in row:
            total = total + value
        sums.append(total)
    return sums


def column_sums(matrix):
    if len(matrix) == 0:
        return []
    columns = len(matrix[0])
    sums = []
    for col in range(columns):
        total = 0
        for row in matrix:
            total = total + row[col]
        sums.append(total)
    return sums


def diagonal_pattern(size):
    table = []
    for row in range(size):
        line = []
        for col in range(size):
            if row == col:
                line.append(0)
            elif row < col:
                line.append(1)
            else:
                line.append(2)
        table.append(line)
    return table


def transform(matrix):
    result = []
    for row in matrix:
        new_row = []
        for value in row:
            if value == 0:
                new_row.append(1)
            else:
                new_row.append(value)
        result.append(new_row)
    return result