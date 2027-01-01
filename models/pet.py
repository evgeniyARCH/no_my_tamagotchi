class Pet:
    "Состояние питомца и допустимые изменения показателей"

    def __init__(self, name, satiety, mood, fatigue):
        if not isinstance(name, str) or not 1 <= len(name.strip()) <= 30:
            # isinstance - проверка типа данных переменной
            raise ValueError("Имя должно содержать от 1 до 30 символов.") # выходит в ошибку, но печатает наш текст
        if not name.strip().isprintable():
            # isprintable - проверка на наличие управляющих символов
            # Управляющие символы - сочетания символов, которые не определяются в памяти, но выполняют команду, например:
            # \n - переход на другую строку, \t - табуляция и т.д.
            raise ValueError("В имени не должно быть управляющих символов.") # выходит в ошибку, но печатает наш текст
        self._name = name.strip() # .strip() удаляет пробелы слева и справа
        self.satiety = satiety
        self.mood = mood
        self.fatigue = fatigue

    def check_level(self, value): # возвращает значение параметра после проверки (используется ниже для setter'а)
        if type(value) is not int or not 0 <= value <= 100:
            # type(value) is not int - возвращает True, если тип данных переменной value - не int (любой, но не int)
            raise ValueError("Показатель должен быть целым числом от 0 до 100.") # выходит в ошибку, но печатает наш текст
        return value

    "Вывод имени питомца без возможности редактирования"
    @property
    def name(self): # выполняет функцию при обращении к переменной имени
        return self._name # возвращает значение соответствующей переменной

    "Вывод сытости питомца с проверкой при желании изменить"
    @property
    def satiety(self): # выполняет функцию при обращении к переменной имени
        return self._satiety # возвращает значение соответствующей переменной

    @satiety.setter
    def satiety(self, value): # выполняет функцию при желании изменить значение переменной
        self._satiety = self.check_level(value) # Функция, проверяющая предлагаемое значение критериям

    "Вывод настроения питомца с проверкой при желании изменить"
    @property
    def mood(self): # выполняет функцию при обращении к переменной имени
        return self._mood # возвращает значение соответствующей переменной

    @mood.setter
    def mood(self, value): # выполняет функцию при желании изменить значение переменной
        self._mood = self.check_level(value) # Функция, проверяющая предлагаемое значение критериям

    "Вывод усталости питомца с проверкой при желании изменить"
    @property
    def fatigue(self): # выполняет функцию при обращении к переменной имени
        return self._fatigue # возвращает значение соответствующей переменной

    @fatigue.setter
    def fatigue(self, value): # выполняет функцию при желании изменить значение переменной
        self._fatigue = self.check_level(value) # Функция, проверяющая предлагаемое значение критериям

    def change(self, satiety, mood, fatigue): # прибавляет к соответсвующим параметрам наешго питомца значения переменных
        for delta in (satiety, mood, fatigue): # цикл, который проверяет все значения по диапазону
            if type(delta) is not int or not -100 <= delta <= 100: # Условие, которое выполняется, если переменная не число или выходит за диапазон [-100, 100]
                raise ValueError("Изменение должно быть целым числом от -100 до 100.") # выходит в ошибку, но печатает наш текст
        self.satiety = max(0, min(100, self.satiety + satiety))
        self.mood = max(0, min(100, self.mood + mood))
        self.fatigue = max(0, min(100, self.fatigue + fatigue))
        # max(0, min(100, self.fatigue + fatigue)) - позволяет при отрицательном значении присвоить 0, а при значении больше ста просто 100 

    def __str__(self): # Функция, вызываемая при выводе класса
        return (f"{self.name}: сытость {self.satiety}/100, "
                f"настроение {self.mood}/100, усталость {self.fatigue}/100")
        # f-строки, в {} переменные, остальное - просто текст
