import json
from pathlib import Path

from models.care_action import CareAction
from models.pet import Pet


class Game:
    """Правила партии; класс ничего не печатает и не запрашивает."""

    def __init__(self, pet, actions, days):
        # actions - список, как в settings.json для ключа "actions"
        if not isinstance(pet, Pet): # проверяет, что переменная pet - не экземпляр класса Pet
            raise ValueError("Для игры нужен питомец.") # выходит в ошибку, но печатает наш текст
        if not isinstance(actions, (list, tuple)) or not 1 <= len(actions) <= 9: 
            # isinstance(actions, (list, tuple)) - проверяет, что actions - список или кортеж
            # 1 <= len(actions) <= 9 - проверка, что число элементов actions не превосходит 9
            raise ValueError("Нужно от 1 до 9 действий.") # выходит в ошибку, но печатает наш текст
        for action in actions:
            if not isinstance(action, CareAction): 
                # isinstance(action, CareAction) - проверяет, что action - экземпляр класс CareAction
                raise ValueError("Все действия должны быть объектами CareAction.") # выходит в ошибку, но печатает наш текст
        if type(days) is not int or not 1 <= days <= 30:
            # выводит ошибку, если тип данных переменной days - не int или если число дней превосходит 30
            raise ValueError("Длительность должна быть целым числом от 1 до 30.") # выходит в ошибку, но печатает наш текст
        self._pet = pet
        self._actions = tuple(actions) # преобразование в tuple (), чтобы нельзя было изменить из вне
        self._days = days
        self._turn = 0 # Количество сделанных ходов

    @classmethod # Метод, позволяющий перед созданием экземпляра класса провести проверку
    def from_file(cls, path): # Функция, которая делает проверку и создает класс
        with Path(path).open(encoding="utf-8") as file:
            data = json.load(file)
        # 2 строки выше открывают файл настроек (путь к которому мы передали в main.py) и преобразует данные json в удобный объект python - словарь (командой json.load(file))
        if not isinstance(data, dict): # ошибка на случай, если data - не словарь (а  список, например)
            raise ValueError("В настройках должен быть JSON-объект.") # выходит в ошибку, но печатает наш текст
        pet_data = data["pet"] # запись в переменную данных из словаря по ключу "pet"
        if not isinstance(pet_data, dict): # ошибка на случай, если pet_data - не словарь (а  список, например)
            raise ValueError("Поле pet должно быть объектом.") # выходит в ошибку, но печатает наш текст
        pet = Pet(pet_data["name"], pet_data["satiety"],
                  pet_data["mood"], pet_data["fatigue"]) # Создание нашего питомца, как экземпляра класса Pet по данным из словаря pet_data по соответсвующим ключам
        if not isinstance(data["actions"], list): # ошибка на случай, если pet_data - не списко (а  словарь, например)
            raise ValueError("Поле actions должно быть списком.") # выходит в ошибку, но печатает наш текст
        actions = [] # создаем переменную, как пустой список 
        for item in data["actions"]: # прогоняем цикл по объектам списка data["actions"]
            if not isinstance(item, dict): # ошибка на случай, если pet_data - не словарь (а  список, например)
                raise ValueError("Каждое действие должно быть объектом.") # выходит в ошибку, но печатает наш текст
            actions.append(CareAction(item["name"], item["satiety"],
                                      item["mood"], item["fatigue"])) # Добавляет в наш новый список элемент - экземпляр класса CareAction
        return cls(pet, actions, data["days"]) # То самое создание и возвращение экземпляра класса

    "Вывод переменной питомца без возможности редактирования"
    @property
    def pet(self):
        return self._pet

    "Вывод переменной с командами без возможности редактирования"
    @property
    def actions(self):
        return self._actions

    "Вывод переменной количества дней без возможности редактирования"
    @property
    def days(self):
        return self._days

    "Вывод переменной выполненных ходов без возможности редактирования"
    @property
    def turn(self):
        return self._turn

    "Вывод переменной состояния (выиграл/проиграл/в игре) без возможности редактирования"
    @property
    def status(self):
        if self.pet.satiety == 0: # Если сытость на нуле, то ты програл
            return "lost"
        if self.turn >= self.days: # Если ты прожил необходимое количество дней, то ты выиграл
            return "won"
        return "playing" # А в любом другом исходе ты продолжаешь играть

    def step(self, number): # Функция, совершающая ход
        if self.status != "playing": # вывод ошибки, если ты не в игре (то есть партия закончена)
            raise ValueError("Партия уже закончена.") # выходит в ошибку, но печатает наш текст
        if type(number) is not int or not 1 <= number <= len(self.actions): # выход в ошибку, если введенная команда - не число или не входит в промежуток
            raise ValueError("Нет действия с таким номером.") # выходит в ошибку, но печатает наш текст
        action = self.actions[number - 1] # Передача в action соответствующего действия (используем [number - 1], так как в списке нумерация начинается с нуля)
        action.apply(self.pet) # выполнение соответствующего action для питомца pet
        self._turn += 1 # увеличение прожитых дней
        return action # возврат команду, которую выполнял

    def __str__(self): # Функция, вызываемая при выводе класса
        return f"Тамагочи: выполнено ходов {self.turn} из {self.days}"
        # f-строки, в {} переменные, остальное - просто текст
