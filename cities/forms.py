from django import forms

from cities.models import City


class CityForm(forms.ModelForm):
    class Meta:
        model = City
        fields = '__all__'

    name = forms.CharField(
        label='Місто',
        max_length=50,
        widget=forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Назва міста'})
    )