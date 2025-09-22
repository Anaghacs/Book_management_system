from rest_framework.response import Response
from rest_framework.views import APIView
from rest_framework import generics, permissions
from book_management_app.models import Book, Purchase
from .serializers import BookSerializer, PurchaseSerializer
from rest_framework.authentication import TokenAuthentication

class IsLibrarian(permissions.BasePermission):
    def has_permission(self, request, view):
        return request.user.is_authenticated and getattr(request.user, "role", None) == "librarian"


class DashboardAPI(APIView):
    authentication_classes = [TokenAuthentication]   # <- add this
    permission_classes = [IsLibrarian]

    def get(self, request):
        data = {
            "books_count": Book.objects.count(),
            "purchases_count": Purchase.objects.count(),
        }
        return Response(data)
    
class BookListAPI(generics.ListAPIView):
    queryset = Book.objects.all()
    serializer_class = BookSerializer
    authentication_classes = [TokenAuthentication]  
    permission_classes = [IsLibrarian]

class PurchaseListAPI(generics.ListAPIView):
    queryset = Purchase.objects.select_related("user", "book").all().order_by("-start_date")
    serializer_class = PurchaseSerializer
    authentication_classes = [TokenAuthentication]  
    permission_classes = [IsLibrarian]


# from django.shortcuts import render
# from django.contrib.auth.decorators import login_required, user_passes_test
# from book_management_app.models import *

# # Only allow librarians
# def is_librarian(user):
#     return user.is_authenticated and user.role == 'librarian'

# @login_required
# @user_passes_test(is_librarian)
# def dashboard(request):
#     return render(request, 'librarian_app/dashboard.html')

# @login_required
# @user_passes_test(is_librarian)
# def list_books(request):
#     books = Book.objects.all()
#     return render(request, 'librarian_app/list_books.html', {'books': books})

# @login_required
# @user_passes_test(is_librarian)
# def purchase_books_details(request):
#     purchases = Purchase.objects.select_related('user', 'book').all().order_by('-start_date')
#     return render(request, 'librarian_app/purchase_books.html', {'purchases': purchases})
