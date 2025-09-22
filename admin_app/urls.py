from django.urls import path
from . import views

app_name = 'admin_app'

urlpatterns = [
    path('dashboard/', views.admin_dashboard, name='dashboard'),
    path('books/create/', views.create_book, name='create_book'),
    path('books/list/', views.list_books, name='list_books'),
    path('books/purchases/', views.books_purchase, name='books_purchase'),
    # path('books/category/', views.books_by_category, name='books_by_category'),  
]
