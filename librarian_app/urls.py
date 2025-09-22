from django.urls import path
from . import views
from .views import DashboardAPI, BookListAPI, PurchaseListAPI

app_name = 'librarian_app'


urlpatterns = [
    # Old template views
    # path('dashboard/', views.dashboard, name='librarian_dashboard'),
    # path('books/', views.list_books, name='list_books'),
    # path('purchases/', views.purchase_books_details, name='purchase_books'),

    # New REST API endpoints
    path('api/dashboard/', DashboardAPI.as_view(), name='api_dashboard'),
    path('api/books/', BookListAPI.as_view(), name='api_books'),
    path('api/purchases/', PurchaseListAPI.as_view(), name='api_purchases'),
]
