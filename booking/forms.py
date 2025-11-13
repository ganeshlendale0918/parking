from django import forms
from .models import Slot

class SlotForm(forms.ModelForm):
    class Meta:
        model = Slot
        fields = ['date', 'start_time', 'end_time', 'duration']
        widgets = {
            'date': forms.DateInput(attrs={'type': 'date', 'class': 'form-control'}),
            'start_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'end_time': forms.TimeInput(attrs={'type': 'time', 'class': 'form-control'}),
            'duration': forms.TextInput(attrs={'placeholder': 'e.g. 1:00:00', 'class': 'form-control'}),
        }
