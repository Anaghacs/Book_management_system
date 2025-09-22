# views.py
from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate
from .models import User
from book_management_app.models import *
from django.contrib import messages
from django.contrib.auth.decorators import user_passes_test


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
            print(f"Logged in user: {user.username}, role: {user.role}")  # debug
            if user.is_superuser:
                return redirect('admin_app:dashboard') 
            elif user.role == 'librarian':
                return redirect('librarian_app:dashboard')
            else:
                return redirect('user_app:dashboard')
        else:
            messages.error(request, 'Invalid username or password')

    return render(request, 'common/login.html')


def user_logout(request):
    logout(request)
    return redirect('login')



def home(request):
    return render(request, 'base.html')



def is_allowed_role(user):
    return user.is_authenticated and user.role in ['admin', 'librarian', 'user']

@user_passes_test(is_allowed_role)
def books_by_category(request):
    categories = Category.objects.all()
    selected_category_id = request.GET.get('category')

    if selected_category_id:
        books = Book.objects.filter(category_id=selected_category_id)
    else:
        books = Book.objects.all()

    return render(request, 'common/books_by_category.html', {
        'books': books,
        'categories': categories,
        'selected_category_id': selected_category_id,
    })
