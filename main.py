from pathlib import Path # Встроенная библиотека python

from models.console_ui import ConsoleUI # Локальная библиотека


ConsoleUI(Path(__file__).with_name("settings.json")).run() # Запуск игры
    # Path(__file__).with_name("settings.json") - функция возвращает путь к папке с файлом параметров
