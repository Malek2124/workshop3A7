from django import forms
from django.contrib.auth.forms import UserCreationForm
from .models import Patient



class InscvriptionPatientForm(UserCreationForm):
    class Meta(UserCreationForm):
        model = Patient
        fields = ('username', 'first_name', 'last_name', 'email', 'national_id', 'phone','birth_date')
        labels = {
            'national_id': 'Numéro de carte nationale',
        }
        widgets = {
            'birth_date': forms.DateInput(attrs={'type': 'date'}),
        }