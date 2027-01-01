from models.pet import Pet


class CareAction:
    "Класс обработчик хода, который позволяет менять все 3 параметра"

    def __init__(self, name, satiety, mood, fatigue):
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 40:
            # not меняет True на False и наоборот
            # isinstance(name, str) - проверка, что переменная - строка
            # 1 <= len(name.strip()) <= 40 - проверка на длину имени
            raise ValueError("Название действия должно содержать 1–40 символов.") # выходит в ошибку, но печатает наш текст
        if not name.strip().isprintable():
            # name.strip().isprintable() - проверяет, что имя состоит из печатных символов
            raise ValueError("В названии действия есть управляющие символы.") # выходит в ошибку, но печатает наш текст
        for delta in (satiety, mood, fatigue): 
            if type(delta) is not int or not -100 <= delta <= 100:
                # type(delta) - возвращает тип данных (текст, целое чсило и т д)
                raise ValueError("Изменение действия должно быть целым от -100 до 100.") # выходит в ошибку, но печатает наш текст
        self._name = name.strip() # .strip() удаляет пробелы слева и справа
        self._changes = (satiety, mood, fatigue) # (1, 2, 3) - кортеж данных

    @property
    def name(self): # выполняет функцию при обращении к переменной имени
        return self._name # возвращает соответствующую переменную


    def apply(self, pet): # применяет изменения в параметрах питомца
        if not isinstance(pet, Pet): # проверяет, что переменная pet - не экземпляр класса Pet
            raise ValueError("Действие можно применить только к питомцу.") # выходит в ошибку, но печатает наш текст
        satiety, mood, fatigue = self._changes # приравнивание кортежа 3-м элементам. Python позволяет так делать
        pet.change(satiety, mood, fatigue) # изменяет параметры питомца на заданные значение

    def __str__(self): # Функция, вызываемая при выводе класса
        satiety, mood, fatigue = self._changes # приравнивание кортежа 3-м элементам. Python позволяет так делать
        return (f"{self.name}: сытость {satiety:+d}, "
                f"настроение {mood:+d}, усталость {fatigue:+d}")
        # f-строки, в {} переменные, остальное - просто текст
        # :+d преобразовывает числа в целые вместе с упоминанием знака (если положительное число, то добавит + перед ним)
