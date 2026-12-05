import requests  # Библиотека для отправки HTTP-запросов (общения с API через интернет)
from urllib.parse import quote  # Функция для безопасного преобразования текста в URL-формат


class ImgAPI:
    # Класс ImgAPI отвечает за работу с сервисом генерации изображений

    def download_image(self, prompt):
        # Метод download_image принимает текстовое описание изображения (prompt)

        encoded_prompt = quote(prompt)
        # Преобразуем текст в безопасный формат для URL
        # Например: "cute robot" → "cute%20robot"
        # Это нужно, чтобы сервер правильно понял запрос

        url = f"https://image.pollinations.ai/image/{encoded_prompt}"
        # Формируем ссылку для запроса к API
        # В URL передаётся описание изображения

        response = requests.get(url)
        # Отправляем GET-запрос на сервер
        # Сервер генерирует изображение и возвращает его в ответе

        with open("generated_image.jpg", "wb") as file:
            # Открываем файл для записи в бинарном режиме (wb)
            # Это обязательно для работы с изображениями

            file.write(response.content)
            # Записываем в файл содержимое ответа сервера
            # response.content содержит байты изображения

        print("Image downloaded!")
        # Сообщаем, что изображение успешно сохранено

        return "generated_image.jpg"
        # Возвращаем имя файла
        # Это пригодится, чтобы бот потом мог отправить изображение пользователю

api = ImgAPI()

if __name__ == "__main__":
    api = ImgAPI()
    api.download_image("cute robot")