from django.shortcuts import render, redirect
from .models import TeamPokemon
from .services import get_pokemon_data, simulate_battle

def index(request):
    if request.method == 'POST' and 'add_pokemon' in request.POST:
        name = request.POST.get('pokemon_name', '').strip().lower()
        if name and not TeamPokemon.objects.filter(name=name).exists():
            if get_pokemon_data(name):
                TeamPokemon.objects.create(name=name)
        return redirect('pokemon:index')

    if request.method == 'POST' and 'delete_pokemon' in request.POST:
        pokemon_id = request.POST.get('pokemon_id')
        TeamPokemon.objects.filter(id=pokemon_id).delete()
        return redirect('pokemon:index')

    search_query = request.GET.get('search', '').strip().lower()
    search_result = get_pokemon_data(search_query) if search_query else None

    team_details = []
    for member in TeamPokemon.objects.all():
        data = get_pokemon_data(member.name)
        if data:
            data['id'] = member.id
            team_details.append(data)

    return render(request, 'pokemon/index.html', {
        'team_details': team_details,
        'search_result': search_result,
        'search_query': search_query,
    })

def battle(request):
    team = TeamPokemon.objects.all()
    battle_log = None
    winner = None

    if request.method == 'POST':
        p1 = request.POST.get('pokemon1')
        p2 = request.POST.get('pokemon2')
        if p1 and p2 and p1 != p2:
            winner, battle_log = simulate_battle(p1, p2)

    return render(request, 'pokemon/battle.html', {
        'team': team,
        'battle_log': battle_log,
        'winner': winner,
    })