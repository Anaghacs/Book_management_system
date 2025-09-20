# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from django.contrib import messages
from .models import User

def register(request):
    if request.method == 'POST':
        username = request.POST['username']
        email = request.POST['email']
        password = request.POST['password']
        role = request.POST.get('role', 'user')  # Default is 'user'

        if User.objects.filter(username=username).exists():
            messages.error(request, 'Username already exists')
        else:
            user = User.objects.create_user(username=username, email=email, password=password, role=role)
            user.save()
            messages.success(request, 'Registration successful')
            return redirect('login')

    return render(request, 'common/registration.html')


from django.contrib.auth import authenticate, login, logout

def user_login(request):
    if request.method == 'POST':
        username = request.POST['username']
        password = request.POST['password']
        user = authenticate(request, username=username, password=password)

        if user is not None:
            login(request, user)
            if user.is_superuser:
                return redirect('/admin/')  # Superadmin goes to Django admin
            elif user.role == 'librarian':
                return redirect('librarian_dashboard')
            else:
                return redirect('user_dashboard')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'common/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')



def home(request):
    return render(request, 'base.html')