import requests  # Импортирую библиотеку requests для работы с HTTP-запросами

class YandexDiskUploader:
    def __init__(self, token):  # Инициализирую класс с токеном авторизации
        self.token = token
        self.headers = {"Authorization": f"OAuth {self.token}"}  # Формирую заголовки для запросов с авторизацией

    def create_folder(self, path):  # Создаю папку на Яндекс.Диске
        url = "https://cloud-api.yandex.net/v1/disk/resources"
        params = {"path": path}
        response = requests.put(url, headers=self.headers, params=params)  # Выполняю PUT-запрос для создания папки

        if response.status_code not in (201, 409):  # Проверяю, создание папки
            raise Exception(f"Не удалось создать папку: {response.status_code} {response.text}")  # Убираю исключение при ошибке
        return True

    def get_upload_url(self, path, overwrite=True):  # Получение URL для загрузки файла
        url = "https://cloud-api.yandex.net/v1/disk/resources/upload"  # URL для получения ссылки на загрузку
        params = {
            "path": path,  # Путь к файлу на Диске
            "overwrite": "true" if overwrite else "false"
        }
        response = requests.get(url, headers=self.headers, params=params)
        if response.status_code == 200:
            return response.json()["href"]  # Возвращаю URL для загрузки из JSON-ответа
        else:
            raise Exception(f"Не удалось получить ссылку на загрузку: {response.status_code} {response.text}")

    def upload_data(self, upload_url, data):  # Загрузка данных по полученному URL
        response = requests.put(upload_url, data=data)  # Выполняю PUT-запрос с данными
        if response.status_code != 201:
            raise Exception(f"Не удалось загрузить файл: {response.status_code} {response.text}")
        return True


