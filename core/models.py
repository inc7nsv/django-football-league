from django.db import models


class SiteSettings(models.Model):
    """ Название проекта """
    name = models.CharField(
        max_length=100,
        default="FOOTBALL LEAGUE",
        verbose_name="Название сайта"
    )

    class Meta:
        verbose_name = "Настройки сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.name
