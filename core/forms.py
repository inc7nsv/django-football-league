from django import forms
from django.core.files.uploadedfile import UploadedFile

from .models import SiteSettings
from .utils import process_image


class SiteSettingsForm(forms.ModelForm):

    class Meta:
        model = SiteSettings
        fields = "__all__"

        widgets = {
            "primary_color": forms.TextInput(
                attrs={"type": "color"}
            ),
            "additional_color": forms.TextInput(
                attrs={"type": "color"}
            )
        }

    # Обработка логотипа
    def clean_logo(self):

        logo = self.cleaned_data.get("logo")

        if isinstance(logo, UploadedFile):

            logo = process_image(
                logo,
                size=(256, 256),
                mode="contain",
                output_format="PNG"
            )

        return logo

    # Обработка фонового изображения
    def clean_background_image(self):

        background_image = self.cleaned_data.get(
            "background_image"
        )

        if isinstance(background_image, UploadedFile):

            background_image = process_image(
                background_image,
                size=(1920, 1080),
                mode="fit",
                output_format="WEBP"
            )

        return background_image