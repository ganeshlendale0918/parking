from django.shortcuts import render

# Create your views here.
from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.decorators import login_required
from .models import CustomUser

def signup_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        role = request.POST['role']
        user = CustomUser.objects.create_user(username=username, password=password, role=role)
        user.save()
        return redirect('login')
    return render(request, 'users/signup.html')

def login_view(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(username=username, password=password)
        if user:
            login(request, user)
            return redirect('dashboard')
        else:
            return render(request, 'users/login.html', {'error': 'Invalid credentials'})
    return render(request, 'users/login.html')

@login_required
def dashboard_view(request):
    if request.user.role == 'admin':
        return render(request, 'users/dashboard.html', {'message': 'Welcome Admin'})
    elif request.user.role == 'operator':
        return render(request, 'users/dashboard.html', {'message': 'Welcome Operator'})
    else:
        return render(request, 'users/dashboard.html', {'message': 'Welcome User'})

def logout_view(request):
    logout(request)
    return redirect('login')
