from yandex_disk_uploader import YandexDiskUploader  # Импортирую класс для Яндекс.Диска
from backup_info_manager import BackupInfoManager  # Импортирую класс для работы с JSON
from cat_image import get_cat_image  # Импортирую функцию для получения картинки

def main():  #  Основа проги
    print("=== Резервное копирование картинок с котиками ===")  # Вывод заголовка

    text = input("Введите текст для картинки: ").strip()
    token = input("Введите токен Я.Д: ").strip()

    if not text or not token:  # Проверяю введены ли данные
        print("Ошибка: нужно ввести текст и токен!")
        return  # Завершаю функцию

    try:  # Обработка исключений
        print("Получаем картинку с котиком...")
        image_data = get_cat_image(text)

        file_size = len(image_data)  # Вычисляю размер в байтах
        print(f"Картинка получена! Размер: {file_size} байт")

        file_name = "".join(c if c.isalnum() else "_" for c in text) + ".jpg"  # Формирую имя файла из текста

        print("Загружаем на Яндекс.Диск...")  # Вывожу сообщение
        uploader = YandexDiskUploader(token)
        folder = "PD-136"  # Указываю имя папки
        uploader.create_folder(folder)  # Создаю папку
        path = f"{folder}/{file_name}"
        upload_url = uploader.get_upload_url(path)
        uploader.upload_data(upload_url, image_data)  # Загружаю данные
        print("Файл успешно загружен на Яндекс.Диск!")

        backup_info = {  # Создаю словарь с информацией
            "filename": file_name,
            "size_bytes": file_size,
            "text": text,
            "folder": folder
        }

        info_manager = BackupInfoManager()  # Создаю экземпляр менеджера
        info_manager.add(backup_info)
        print("Информация сохранена в backup_info.json")

    except Exception as e:
        print(f"Произошла ошибка: {e}")  # Вывожу ошибку

if __name__ == "__main__":
    main()