from django.urls import path
from . import views

# app_name = 'book_management_app'


    
urlpatterns = [
    path('', views.home, name='home'),
    path('register/', views.register, name='register'),  # <- Must exist
    path('login/', views.user_login, name='login'),
    path('logout/', views.user_logout, name='logout'),
    path('books/category/', views.books_by_category, name='books_by_category'),  

    # path('user/dashboard/', views.user_dashboard, name='user_dashboard'),
    # path('librarian/dashboard/', views.librarian_dashboard, name='librarian_dashboard'),
    # path('superadmin/dashboard/', views.superadmin_dashboard, name='superadmin_dashboard'),
]

    # Dashboards
    
    # path('books/', views.book_list, name='book_list'),  # All books
    # path('books/<int:pk>/', views.book_detail, name='book_detail'),  # Book detail
    # path('category/<str:category>/', views.category_books, name='category_books'),  # Books by category

