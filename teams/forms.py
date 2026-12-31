
from django import forms
from django.core.files.uploadedfile import UploadedFile

from core.utils import process_image
from .models import Team


class TeamForm(forms.ModelForm):

    class Meta:
        model = Team

        fields = [
            "name",
            "logo",
            "description",
            "is_active"
        ]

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
