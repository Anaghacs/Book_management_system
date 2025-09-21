from django.shortcuts import render, redirect
from django.contrib.auth.decorators import user_passes_test
from book_management_app.models import *
from django.contrib import messages


def is_superadmin(user):
    return user.is_superuser

@user_passes_test(is_superadmin)
def admin_dashboard(request):
    return render(request, 'admin_app/dashboard.html')

@user_passes_test(is_superadmin)
def create_book(request):
    if request.method == "POST":
        category = Category.objects.get(id=request.POST['category'])
    return render(request, 'admin_app/create_book.html')

@user_passes_test(is_superadmin)
def list_books(request):
    books = Book.objects.all()  
    return render(request, 'admin_app/list_books.html', {"books": books})

@user_passes_test(is_superadmin)
def create_book(request):
    categories = Category.objects.all()  
    if request.method == "POST":
        title = request.POST.get('title')
        author = request.POST.get('author')
        category_id = request.POST.get('category')
        available_copies = int(request.POST.get('available_copies', 1))

        if not title or not author or not category_id:
            messages.error(request, "All fields are required!")
            return render(request, 'admin_app/create_book.html', {"categories": categories})

        from django.shortcuts import get_object_or_404
        category = get_object_or_404(Category, id=category_id)

        Book.objects.create(
            title=title,
            author=author,
            category=category,
            available_copies=available_copies
        )
        messages.success(request, "Book created successfully!")
        return redirect('admin_app:list_books')

    return render(request, 'admin_app/create_book.html', {"categories": categories})



# @user_passes_test(is_superadmin)
# def books_by_category(request):
#     categories = Category.objects.all()
#     selected_category_id = request.GET.get('category')  

#     if selected_category_id:
#         books = Book.objects.filter(category_id=selected_category_id)
#     else:
#         books = Book.objects.all()  

#     return render(request, 'common/books_by_category.html', {
#         'books': books,
#         'categories': categories,
#         'selected_category_id': selected_category_id,
#     })