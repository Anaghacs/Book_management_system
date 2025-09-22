from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .models import Purchase
from datetime import timedelta

def send_overdue_reminders():
    today = timezone.now().date()
    overdue_purchases = Purchase.objects.filter(end_date__lt=today, delivered=False)

    for purchase in overdue_purchases:
        user_email = purchase.user.email
        book_title = purchase.book.title
        end_date = purchase.end_date

        subject = f"Reminder: Please return the book '{book_title}'"
        message = f"""
            Hi {purchase.user.username},

            This is a reminder that your book '{book_title}' was due for return on {end_date}.
            Please return it as soon as possible.

            Thanks,
            Library Team
            """
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user_email], fail_silently=False)
