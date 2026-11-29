import requests

# Базовый URL
BASE_URL = "https://pokeapi.co/api/v2"

#Получение первых 20 покемонов
def get_pokemon_list(limit=20):
    print(f"Запрашиваем список из {limit} покемонов...")
    url = f"{BASE_URL}/pokemon?limit={limit}"

    # Отправление get-запроса
    response = requests.get(url)
    response.raise_for_status()
    data = response.json()  # преобразование ответа в формат json

    # Извлекаем имена из списка результатов
    pokemon_names = [pokemon["name"] for pokemon in data["results"]]
    return pokemon_names

# по имени находит  и выводит информацию о выбранном покемоне
def get_pokemon_details(pokemon_name):
    print(f"\nЗапрашиваем информацию о покемоне '{pokemon_name}'...")
    url = f"{BASE_URL}/pokemon/{pokemon_name.lower()}"

    response = requests.get(url)

    # Проверка существует ли такой покемон
    if response.status_code == 404:
        print(f"Покемон с именем '{pokemon_name}' не найден. Проверьте написание.")
        return

    response.raise_for_status()
    data = response.json()

    name = data["name"]

    # проходим по списку и берем имя каждого типа
    types = [t["type"]["name"] for t in data["types"]]

    weight_kg = data["weight"] / 10
    height_m = data["height"] / 10

    # собираем имена всех способностей
    abilities = [a["ability"]["name"] for a in data["abilities"]]

    # вывод информации
    print(f"Информация о покемоне: {name.capitalize()}")
    print(f"Имя: {name}")
    print(f"Тип: {', '.join(types)}")
    print(f"Вес: {weight_kg} кг")
    print(f"Рост: {height_m} м")
    print(f"Способности: {', '.join(abilities)}")

if __name__ == "__main__":
    pokemon_list = get_pokemon_list(20)
    print("\nСписок первых 20 покемонов:")
    for i, name in enumerate(pokemon_list, 1):
        print(f"{i}. {name}")

    user_input = input("Имя покемона: ")

    get_pokemon_details(user_input)
