
from .models import  *
from django import forms

class RejaForm(forms.ModelForm):
    class Meta:
        model = Reja
        fields = "__all__"