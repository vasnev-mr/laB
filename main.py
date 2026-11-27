from pathlib import Path
from files_lab import read_matrix, selected_sum
from table import row_sums, column_sums


def read_positive_integer():
    while True:
        text = input("Введите целое число больше нуля: ")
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
source = folder / "matrix.txt"
report = folder / "report.txt"


number = read_positive_integer()
print("Принято:", number)

try:
    matrix = read_matrix(source)
except FileNotFoundError:
    print("Файл matrix.txt не найден")
except UnicodeError:
    print("Ошибка кодировки файла matrix.txt")
except OSError:
    print("Ошибка доступа к файлу matrix.txt")
except ValueError as error:
    print("Ошибка формата:", error)
else:
    sums_rows = row_sums(matrix)
    sums_cols = column_sums(matrix)
    variant = selected_sum(matrix)

    text = "Суммы строк: " + " ".join(str(x) for x in sums_rows) + "\n"
    text = text + "Суммы столбцов: " + " ".join(str(x) for x in sums_cols) + "\n"
    text = text + "Результат варианта: " + str(variant) + "\n"

    with open(report, "w", encoding="utf-8") as file:
        file.write(text)

    print("Отчёт записан в report.txt")