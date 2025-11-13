from django.shortcuts import render

# Create your views here.
from django.shortcuts import render
from .forms import PredictForm
import pickle
import os
import numpy as np

# Load the model once at startup
MODEL_PATH = os.path.join(os.path.dirname(__file__), 'dynamic_price_xgb_model.pkl')
with open(MODEL_PATH, 'rb') as f:
    model = pickle.load(f)


def price_predict(request):
    prediction = None
    if request.method == 'POST':
        form = PredictForm(request.POST)
        if form.is_valid():
            # Extract features
            Capacity = form.cleaned_data['Capacity']
            Occupancy = form.cleaned_data['Occupancy']
            VehicleType = int(form.cleaned_data['VehicleType'])
            QueueLength = form.cleaned_data['QueueLength']
            Hour = form.cleaned_data['Hour']

            # Create input array for model (reshape as 2D)
            input_features = np.array([[Capacity, Occupancy, VehicleType, QueueLength, Hour]])
            prediction = model.predict(input_features)[0]
    else:
        form = PredictForm()

    return render(request, 'predict/predict_form.html', {'form': form, 'prediction': prediction})

from django.shortcuts import render

def predict_page(request):
    return render(request, 'predict/predict_page.html')