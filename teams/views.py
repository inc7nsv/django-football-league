from django.shortcuts import render

from .models import Team


def teams(request):
    teams_list = Team.objects.all()

    context = {
        "teams": teams_list,
        "total_teams": teams_list.count(),
    }

    return render(request, "teams.html", context)