# TODO импортировать необходимые молули
import csv # Импортируем модули для работы с CSV и JSON
import json

INPUT_FILENAME = "input.csv" # Имя CSV файла
OUTPUT_FILENAME = "output.json" # Имя JSON файла


def task():
    with open(INPUT_FILENAME, 'r') as csv_file:  # Открываем файл с режимом чтения
        Rreader = csv.DictReader(csv_file)  # Команда, которая умеет читать CSV-файлы
        data = list(Rreader)

    with open(OUTPUT_FILENAME, 'w') as json_file:  # Открываем файл с режимом записи
        json.dump(data, json_file, indent=4)  # Функция, которая записывает Python-объект в JSON-файл и ставит 4 пробела

if __name__ == '__main__':
    task()

with open(OUTPUT_FILENAME, 'r') as output_f: # Открываем созданный JSON файл и выводим его содержимое построчно
    for line in output_f:
        print(line, end="")