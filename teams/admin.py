
from django.contrib import admin

from .models import Team
from .forms import TeamForm


@admin.register(Team)
class TeamAdmin(admin.ModelAdmin):

    form = TeamForm

    list_display = (
        "id",
        "name",
        "is_active",
        "created_at"
    )

    list_display_links = (
        "id",
        "name"
    )

    search_fields = (
        "name",
    )

    list_filter = (
        "is_active",
    )

    readonly_fields = (
        "created_at",
        "updated_at"
    )

    list_per_page = 20

    fieldsets = (
        (
            "Основная информация",
            {
                "fields": (
                    "name",
                    "logo",
                    "description",
                    "is_active"
                )
            }
        ),
        (
            "Служебная информация",
            {
                "fields": (
                    "created_at",
                    "updated_at"
                )
            }
        )
    )
