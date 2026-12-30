from django.shortcuts import render


def page_accueil(request):
    """Affiche la page qui explique le projet."""
    return render(request, "accueil/index.html")
