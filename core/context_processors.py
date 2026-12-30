from .models import SiteSettings


def site_settings(request):
    """Название сайта"""
    settings = SiteSettings.objects.first()

    return {
        "site_settings": settings
    }