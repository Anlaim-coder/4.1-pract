import requests

DOG_API_BASE = "https://dog.ceo/api"

#Отсортированный список всех пород
def get_all_breeds():
    try:
        response = requests.get(f"{DOG_API_BASE}/breeds/list/all")
        response.raise_for_status()
        data = response.json()
        # data['message'] — это словарь {порода: [подпороды]}
        breeds = list(data.get("message", {}).keys())
        return sorted(breeds)
    except requests.RequestException:
        return []

# случайный url
def get_breed_image(breed):
    try:
        response = requests.get(f"{DOG_API_BASE}/breed/{breed}/images/random")
        response.raise_for_status()
        data = response.json()
        return data.get("message")
    except requests.RequestException:
        return None