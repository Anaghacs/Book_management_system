# book_management_app/management/commands/send_overdue.py
from django.core.management.base import BaseCommand
from book_management_app.task import send_overdue_reminders

class Command(BaseCommand):
    help = "Send overdue book reminder emails"

    def handle(self, *args, **kwargs):
        send_overdue_reminders()
        self.stdout.write(self.style.SUCCESS("Overdue reminders sent successfully"))
