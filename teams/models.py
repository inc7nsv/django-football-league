
from django.db import models


class Team(models.Model):

    name = models.CharField(
        max_length=100,
        unique=True,
        verbose_name="Название команды"
    )

    logo = models.ImageField(
        upload_to="teams/logos/",
        blank=True,
        verbose_name="Эмблема команды"
    )

    description = models.TextField(
        blank=True,
        verbose_name="Описание команды"
    )

    is_active = models.BooleanField(
        default=True,
        verbose_name="Активная команда"
    )

    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name="Дата создания"
    )

    updated_at = models.DateTimeField(
        auto_now=True,
        verbose_name="Дата изменения"
    )

    class Meta:
        verbose_name = "Команда"
        verbose_name_plural = "Команды"
        ordering = ["name"]

    def __str__(self):
        return self.name
