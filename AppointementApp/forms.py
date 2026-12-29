from django import forms

from .models import Appointement


class AppointementForm(forms.ModelForm):
    class Meta:
        model = Appointement
        fields = ['appointment_date','reason']  # noqa: RUF012
        labels = {  # noqa: RUF012
            'appointment_date': 'Date du rendez-vous',
            'reason': 'Raison/Motif',
        }
        widgets = {  # noqa: RUF012
            'appointment_date': forms.DateInput(
                attrs={'type': 'date'},
                format='%Y-%m-%d'),
            'reason': forms.Textarea(attrs={'rows': 3}),
        }