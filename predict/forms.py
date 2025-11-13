# from django import forms

# VEHICLE_CHOICES = (
#     (0, 'Car'),
#     (1, 'Bike'),
#     (2, 'Truck'),
# )

# class PredictForm(forms.Form):
#     Capacity = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
#     Occupancy = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
#     VehicleType = forms.ChoiceField(choices=VEHICLE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))
#     QueueLength = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
#     Hour = forms.IntegerField(min_value=1, max_value=24, widget=forms.NumberInput(attrs={'class': 'form-control'}))


from django import forms

VEHICLE_CHOICES = (
    (0, 'Car'),
    (1, 'Bike'),
    (2, 'Truck'),
)

class PredictForm(forms.Form):
    Capacity = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    Occupancy = forms.FloatField(min_value=0.0, max_value=1.0, widget=forms.NumberInput(attrs={
        'class': 'form-control',
        'step': '0.01',
        'placeholder': 'Enter value between 0.0 - 1.0'
    }))
    VehicleType = forms.ChoiceField(choices=VEHICLE_CHOICES, widget=forms.Select(attrs={'class': 'form-control'}))
    QueueLength = forms.IntegerField(min_value=0, widget=forms.NumberInput(attrs={'class': 'form-control'}))
    Hour = forms.IntegerField(min_value=1, max_value=24, widget=forms.NumberInput(attrs={'class': 'form-control'}))
