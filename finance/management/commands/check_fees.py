from django.core.management.base import BaseCommand
from finance.models import FeeInvoice
from users.models import Notification

class Command(BaseCommand):
    help = 'Checks for unpaid fees and generates notification alerts for students'

    def handle(self, *args, **options):
        unpaid_invoices = FeeInvoice.objects.filter(status='Unpaid')
        count = 0
        for invoice in unpaid_invoices:
            # Check if warning already sent recently? For simplicity, we just send a warning.
            title = f"Fee Reminder: {invoice.fee_type}"
            message = f"You have an unpaid invoice of ${invoice.amount} due on {invoice.due_date}. Please clear your dues."
            
            # Avoid spamming duplicates
            if not Notification.objects.filter(user=invoice.student, title=title, is_read=False).exists():
                Notification.objects.create(
                    user=invoice.student,
                    title=title,
                    message=message,
                    type="warning"
                )
                count += 1
                
        self.stdout.write(self.style.SUCCESS(f'Successfully generated {count} fee reminder notifications.'))
