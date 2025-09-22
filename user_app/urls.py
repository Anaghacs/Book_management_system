from django.urls import path
from . import views

app_name = 'user_app'

urlpatterns = [
    path('dashboard/', views.dashboard, name='dashboard'),
    path('purchase/<int:book_id>/', views.purchase_book, name='purchase_book'),
    path('books/purchases/', views.purchase_books, name='purchase_books'),  # <-- new
]
