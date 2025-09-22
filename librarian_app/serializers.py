from rest_framework import serializers
from book_management_app.models import Book, Purchase


class BookSerializer(serializers.ModelSerializer):
    class Meta:
        model = Book
        fields = '__all__'  


class PurchaseSerializer(serializers.ModelSerializer):
    user = serializers.StringRelatedField()
    book = BookSerializer()

    class Meta:
        model = Purchase
        fields = '__all__'
