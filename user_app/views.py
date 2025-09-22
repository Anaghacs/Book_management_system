from django.shortcuts import render, get_object_or_404

from django.contrib.auth.decorators import login_required
from book_management_app.models import *

from django.core.mail import send_mail
from django.conf import settings

from django.utils import timezone
from datetime import timedelta


@login_required
def dashboard(request):
    return render(request, 'user_app/dashboard.html')

@login_required
def purchase_book(request, book_id):
    book = get_object_or_404(Book, id=book_id)
    user = request.user  

    if request.method == "POST":
        start_date_str = request.POST.get("start_date")
        if start_date_str:
            start_date = timezone.datetime.strptime(start_date_str, "%Y-%m-%d").date()
        else:
            start_date = timezone.now().date()

        end_date = start_date + timedelta(days=7)

        purchase = Purchase.objects.create(
            user=user,
            book=book,
            start_date=start_date,
            end_date=end_date,
            delivered=False
        )

        # Decrease available copies if any
        if book.available_copies > 0:
            book.available_copies -= 1
            book.save()

        # Send email to admin
        subject = f"New Book Purchase - {book.title}"
        message = (
            f"User: {user.username}\n"
            f"Email: {user.email}\n"
            f"Book: {book.title}\n"
            f"Author: {book.author}\n"
            f"Category: {book.category}\n"
            f"Start Date: {start_date}\n"
            f"Delivery Date: {end_date}\n"
        )
        send_mail(subject, message, settings.DEFAULT_FROM_EMAIL, [settings.ADMIN_EMAIL], fail_silently=False)

        return render(request, "user_app/purchase_success.html", {"purchase": purchase})

    return render(request, "user_app/purchase_details.html", {
        "book": book,
        "user": user,
        "today": timezone.now().date(),
    })


@login_required
def purchase_books(request):
    # Get purchases only for the logged-in user
    purchases = Purchase.objects.filter(user=request.user).select_related('book').order_by('-start_date')
    
    context = {
        'purchases': purchases
    }
    return render(request, 'user_app/book_purchase.html', context)

