import csv
import json

# TODO импортировать необходимые молули


INPUT_FILENAME = "input.csv"
OUTPUT_FILENAME = "output.json"


def task() -> None:
    with open(INPUT_FILENAME, "r", encoding="utf-8", newline="") as input_f:
        data = list(csv.DictReader(input_f))  # TODO считать содержимое csv файла

    with open(OUTPUT_FILENAME, "w", encoding="utf-8") as output_f:
        json.dump(data, output_f, indent=4)  # TODO Сериализовать в файл с отступами равными 4


if __name__ == '__main__':
    # Нужно для проверки
    task()

    with open(OUTPUT_FILENAME) as output_f:
        for line in output_f:
            print(line, end="")
