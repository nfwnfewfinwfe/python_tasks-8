import requests

print("=== Завдання 1: Виконання GET-запиту ===")
try:
    response = requests.get("https://httpbin.org/get")
    print("Статус-код:", response.status_code)
    print("Вміст сторінки:")
    print(response.text)
except requests.exceptions.RequestException as e:
    print("Помилка GET-запиту:", e)


print("\n=== Завдання 2: GET-запит з параметрами ===")
params = {
    "name": "Kostya",
    "lesson": "Python HTTP"
}
try:
    response = requests.get("https://httpbin.org/get", params=params)
    print("URL з параметрами:", response.url)
    print("Отримані дані:")
    print(response.text)
except requests.exceptions.RequestException as e:
    print("Помилка GET із параметрами:", e)


print("\n=== Завдання 3: POST-запит ===")
data = {
    "username": "admin",
    "password": "12345"
}
try:
    response = requests.post("https://httpbin.org/post", data=data)
    print("Відповідь сервера:")
    print(response.text)
except requests.exceptions.RequestException as e:
    print("Помилка POST-запиту:", e)


print("\n=== Завдання 4: Обробка відповіді ===")
try:
    response = requests.get("https://httpbin.org/get")
    print("Заголовки відповіді:")
    for key, value in response.headers.items():
        print(f"{key}: {value}")
except requests.exceptions.RequestException as e:
    print("Помилка:", e)


print("\n=== Завдання 5: Обробка помилок ===")
try:
    response = requests.get("https://wrong_url_test.com")
except requests.exceptions.RequestException as e:
    print("Сталася помилка:", e)


print("\n=== Завдання 6: Збереження вмісту у файл ===")
try:
    response = requests.get("https://httpbin.org/html")
    with open("page.html", "w", encoding="utf-8") as file:
        file.write(response.text)
    print("Вміст збережено у файл page.html")
except requests.exceptions.RequestException as e:
    print("Помилка збереження:", e)