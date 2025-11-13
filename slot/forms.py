from django import forms
from .models import ParkingSlot

class ParkingSlotForm(forms.ModelForm):
    class Meta:
        model = ParkingSlot
        fields = ['slot_number', 'status']
        widgets = {
            'slot_number': forms.TextInput(attrs={'class': 'form-control', 'placeholder': 'Enter Slot Number'}),
            'status': forms.Select(attrs={'class': 'form-control'}),
        }
