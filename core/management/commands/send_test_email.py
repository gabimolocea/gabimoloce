from django.core.management.base import BaseCommand
from core.email_utils import send_test_email


class Command(BaseCommand):
    help = 'Send a test email to verify email configuration'

    def add_arguments(self, parser):
        parser.add_argument(
            'email',
            type=str,
            help='Email address to send test email to'
        )
        parser.add_argument(
            '--type',
            type=str,
            default='case_study',
            choices=['case_study', 'blog_post'],
            help='Type of test email to send (default: case_study)'
        )

    def handle(self, *args, **options):
        email = options['email']
        email_type = options['type']
        
        self.stdout.write(f'Sending test {email_type} email to {email}...')
        
        success = send_test_email(email, content_type=email_type)
        
        if success:
            self.stdout.write(self.style.SUCCESS(f'✓ Test email sent successfully to {email}'))
        else:
            self.stdout.write(self.style.ERROR(f'✗ Failed to send test email to {email}'))
            self.stdout.write('Check your email settings in settings.py')
