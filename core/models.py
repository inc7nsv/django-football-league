from django.db import models
from django.core.validators import RegexValidator


class SiteSettings(models.Model):
    """ Название проекта """
    # Настройка названия сайта
    name = models.CharField(
        max_length=100,
        default="FOOTBALL LEAGUE",
        verbose_name="Название сайта"
    )

    # Логотип сайта
    logo = models.ImageField(
        upload_to="logos/",
        blank=True,
        verbose_name="Логотип сайта"
    )

    # Заголовок главной страницы
    title = models.CharField(
        max_length=100,
        default="Любительская футбольная лига",
        verbose_name="Заголовок главной страницы"
    )

    # Описание главной страницы
    description = models.TextField(
        max_length=500,
        default="Единое пространство для команд, игроков и болельщиков. "
                "Актуальные результаты матчей, расписание турниров "
                "и статистика участников — всё о жизни нашей футбольной лиги.",
        verbose_name="Описание главной страницы"
    )

    # Фоновое изображение главной страницы
    background_image = models.ImageField(
        upload_to="backgrounds/",
        blank=True,
        verbose_name="Фоновое изображение главной страницы"
    )

    # Настройка основного цвета сайта
    primary_color = models.CharField(
        max_length=7,
        default="#163d2b",
        verbose_name="Основной цвет сайта",
        validators=[
            RegexValidator(
                regex=r"\A#[0-9a-fA-F]{6}\Z",
                message="Введите корректный HEX-код цвета."
            )
        ]
    )

    # Настройка дополнительного цвета
    additional_color = models.CharField(
        max_length=7,
        default="#FFFFFF",
        verbose_name="Дополнительный цвет сайта",
        validators=[
            RegexValidator(
                regex=r"\A#[0-9a-fA-F]{6}\Z",
                message="Введите корректный HEX-код цвета."
            )
        ]
    )


    class Meta:
        verbose_name = "Настройки сайта"
        verbose_name_plural = "Настройки сайта"

    def __str__(self):
        return self.name
