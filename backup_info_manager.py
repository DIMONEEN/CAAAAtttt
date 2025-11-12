import json  # Импортирую библиотеку json
import os  # Импортирую библиотеку os

class BackupInfoManager:  # Определяем класс Бэка для работы с JSON-файлом
    def __init__(self, file_path="backup_info.json"):  # Инициализирую класс с путём к файлу
        self.file_path = file_path
        self.data = self._load()

    def _load(self):  # Приватный вариант для загрузки данных из JSON
        if os.path.exists(self.file_path):  # Проверяю существование файла
            with open(self.file_path, "r") as f:  # Открываю файл на чтение
                return json.load(f)  # Загружаю JSON-данные
        return []

    def add(self, info):  # Добавление новой информации
        self.data.append(info)
        self._save()

    def _save(self):  # Метод для сохранения данных в JSON
        with open(self.file_path, "w") as f:
            json.dump(self.data, f, indent=2)