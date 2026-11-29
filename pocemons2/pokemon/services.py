import requests
import random

BASE_URL = "https://pokeapi.co/api/v2"

def get_pokemon_data(name):
    try:
        response = requests.get(f"{BASE_URL}/pokemon/{name.lower()}")
        if response.status_code == 404:
            return None
        response.raise_for_status()
        data = response.json()
        stats = {s['stat']['name']: s['base_stat'] for s in data['stats']}
        return {
            'name': data['name'],
            'types': [t['type']['name'] for t in data['types']],
            'hp': stats.get('hp', 50),
            'attack': stats.get('attack', 50),
            'defense': stats.get('defense', 50),
            'speed': stats.get('speed', 50),
            'sprite': data['sprites']['front_default'],
        }
    except requests.RequestException:
        return None

def simulate_battle(p1_name, p2_name):
    p1 = get_pokemon_data(p1_name)
    p2 = get_pokemon_data(p2_name)
    if not p1 or not p2:
        return None, ["Не удалось получить данные о покемонах."]

    first, second = (p1, p2) if p1['speed'] >= p2['speed'] else (p2, p1)
    log = [f"⚡ {first['name']} быстрее и бьёт первым!"]

    dmg_to_second = max(1, first['attack'] - second['defense'] + random.randint(-5, 10))
    log.append(f"{first['name']} наносит {dmg_to_second} урона по {second['name']}.")

    dmg_to_first = max(1, second['attack'] - first['defense'] + random.randint(-5, 10))
    log.append(f"{second['name']} отвечает: {dmg_to_first} урона по {first['name']}.")

    ratio_first = dmg_to_second / second['hp']
    ratio_second = dmg_to_first / first['hp']
    if ratio_first > ratio_second:
        winner = first['name']
    elif ratio_second > ratio_first:
        winner = second['name']
    else:
        winner = "ничья"

    log.append(f"🏆 Победитель: {winner}")
    return winner, log