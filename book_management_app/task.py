from django.utils import timezone
from django.core.mail import send_mail
from django.conf import settings
from .models import Purchase

def send_overdue_reminders():
    today = timezone.now().date()
    overdue_purchases = Purchase.objects.filter(end_date__lt=today, delivered=False)

    for purchase in overdue_purchases:
        if purchase.user.email:
            send_mail(
                subject="Overdue Book Reminder",
                message=f"Hi {purchase.user.username},\n\n"
                        f"The book '{purchase.book.title}' you borrowed was due on {purchase.end_date}.\n"
                        f"Please return it as soon as possible.",
                from_email=settings.DEFAULT_FROM_EMAIL,
                recipient_list=[purchase.user.email],
                fail_silently=True,
            )
