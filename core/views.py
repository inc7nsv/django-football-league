from django.shortcuts import render

def home(request):
    return render(request, 'home.html')


def tournaments(request):
    return render(request, 'tournaments.html')


def players(request):
    return render(request, 'players.html')


def teams(request):
    return render(request, 'teams.html')
