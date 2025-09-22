from django.core.management.base import BaseCommand
from django.utils import timezone
from django.core.mail import send_mail
from book_management_app.models import Purchase
from django.conf import settings

class Command(BaseCommand):
    help = "Send warning emails to users after delivery date"

    def handle(self, *args, **kwargs):
        today = timezone.now().date()
        purchases = Purchase.objects.filter(end_date__lt=today, delivered=False, warning_sent=False)
        
        for purchase in purchases:
            user = purchase.user
            book = purchase.book

            subject = f"Book Delivery Overdue - {book.title}"
            message = (
                f"Dear {user.username},\n\n"
                f"The delivery date for the book '{book.title}' has passed.\n"
                f"Please return the book or contact the library.\n\n"
                f"Start Date: {purchase.start_date}\n"
                f"Delivery Date: {purchase.end_date}\n\n"
                f"Thank you,\nLibrary Admin"
            )

            send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [user.email], fail_silently=False)
            purchase.warning_sent = True
            purchase.save()
            self.stdout.write(f"Warning email sent to {user.email} for book {book.title}")
