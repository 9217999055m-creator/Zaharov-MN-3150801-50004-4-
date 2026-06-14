# TODO решите задачу

import json # Команда для работы с json
class Sol:  # Создаем класс Sol
    def task(self) -> float:  #С оздаём метод task
        with open('input.json', 'r',) as file:  # Открываем файл json, используем режим чтения, даём имя файловому объекту
            Dat = json.load(file)  # Читаем содержимое файла и превращаем их в объекты Python
        Spisok = []   # Создаем пустой список

        for item in Dat:  # Заполняем список
            product = item['score'] * item['weight']
            Spisok.append(product)

        SUM = sum(Spisok)  # Суммируем все элементы списка
        Res = round(SUM, 3)  # Округляем сумму до 3 знаков после запятой
        return Res   # Возвращаем результат из функции


if __name__ == '__main__':  #
    print(Sol().task())
