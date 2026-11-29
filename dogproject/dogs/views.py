from django.shortcuts import render
from .services import get_all_breeds, get_breed_image


def index(request):
    all_breeds = get_all_breeds()

    if request.method == "POST":
        raw_input = request.POST.get("breeds_input", "")

        requested_breeds = [
            b.strip().lower()
            for b in raw_input.split(",")
            if b.strip()
        ]

        # Для каждой запрошенной породы получаем картинку
        results = []
        for breed in requested_breeds:
            # Проверяем, существует ли порода
            if breed in all_breeds:
                image_url = get_breed_image(breed)
                results.append({
                    "name": breed,
                    "image": image_url,
                    "valid": True
                })
            else:
                results.append({
                    "name": breed,
                    "image": None,
                    "valid": False
                })

        # Передаем результаты в контекст
        context = {
            "all_breeds": all_breeds,
            "results": results,
            "user_input": raw_input,
        }
    else:
        context = {
            "all_breeds": all_breeds,
            "results": None,
            "user_input": "",
        }

    return render(request, "dogs/index.html", context)