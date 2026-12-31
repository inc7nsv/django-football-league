from django import forms
from .models import SiteSettings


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