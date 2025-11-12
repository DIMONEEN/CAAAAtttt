import requests  # Импортирую библиотеку requests для работы с HTTP-запросами

def get_cat_image(text):  # Функция для получения картинки с котиком
    url = f"https://cataas.com/cat/says/{text}"  # Формирую URL с текстом для картинки
    response = requests.get(url)
    if response.status_code == 200:
        return response.content
    else:
        raise Exception(f"Не удалось получить картинку с котиком: {response.status_code}")