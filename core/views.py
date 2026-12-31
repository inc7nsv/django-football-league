from django.shortcuts import render
from teams.models import Team

def home(request):
    random_teams = list(Team.objects.order_by("?")[:4])

    while len(random_teams) < 4:
        random_teams.append(None)

    context = {
        "random_teams": random_teams,
    }

    return render(request, "home.html", context)


def tournaments(request):
    return render(request, 'tournaments.html')


def players(request):
    return render(request, 'players.html')


