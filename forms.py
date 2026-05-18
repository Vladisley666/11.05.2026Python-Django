from django import forms
from .models import Country

class CountryForm(forms.ModelForm):
    class Meta:
        model = Country
        fields = ['name', 'capital', 'population', 'area', 'continent']
        widgets = {
            'name': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Наприклад: Україна'}),
            'continent': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Наприклад: Європа'}),
        }