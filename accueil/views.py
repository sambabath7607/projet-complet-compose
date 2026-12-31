from django.shortcuts import render
from django.http import JsonResponse



def page_accueil(request):
    """Affiche la page qui explique le projet."""
    return render(request, "accueil/index.html")


def page_sante(request):
    """Répond à Docker que le site fonctionne."""
    return JsonResponse({"Service_Web: etat": "ok"})