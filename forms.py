from django import forms
from .models import Restaurant

class RestaurantForm(forms.ModelForm):
    class Meta:
        model = Restaurant
        fields = ['name', 'specialization', 'address', 'website', 'phone']
        widgets = {
            'address': forms.Textarea(attrs={'rows': 3}),
            'name': forms.TextInput(attrs={'placeholder': 'Введіть назву...'}),
            'specialization': forms.TextInput(attrs={'placeholder': 'Наприклад: Італійська кухня'}),
        }