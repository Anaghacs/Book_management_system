from django.db import models
from django.contrib.auth.models import AbstractUser
from django.utils import timezone
from datetime import timedelta



# Custom user
class User(AbstractUser):
    ROLE_CHOICES = (
        ('admin', 'Admin'),
        ('librarian', 'Librarian'),
        ('user', 'User'),
    )
    role = models.CharField(max_length=20, choices=ROLE_CHOICES, default='user')

class Category(models.Model):
    CATEGORY_CHOICES = (
        ('novel', 'Novel'),
        ('science', 'Science'),
        ('history', 'History'),
        ('biography', 'Biography'),
        ('children', 'Children'),
        ('fantasy', 'Fantasy'),
        ('technology', 'Technology'),
        ('religion', 'Religion'),
        ('education', 'Education'),
        ('others', 'Others'),
    )

    name = models.CharField(max_length=100, choices=CATEGORY_CHOICES, default='novel')

    def __str__(self):
        return self.get_name_display()   # show human-readable label in admin



class Book(models.Model):
    title = models.CharField(max_length=200)
    author = models.CharField(max_length=100)
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name="books")
    available_copies = models.IntegerField(default=1)

    def __str__(self):
        return self.title



def default_end_date():
    return timezone.now().date() + timedelta(days=7)


class Purchase(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE, related_name="purchases")
    book = models.ForeignKey(Book, on_delete=models.CASCADE, related_name="purchases")
    start_date = models.DateField(default=timezone.now)
    end_date = models.DateField(default=default_end_date)  # <- use named function
    delivered = models.BooleanField(default=False)
    warning_sent = models.BooleanField(default=False)  # <-- new field

    def __str__(self):
        return f"{self.user.username} purchased {self.book.title}"
