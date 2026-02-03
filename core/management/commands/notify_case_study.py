from django.core.management.base import BaseCommand
from work.models import CaseStudyPage
from core.email_utils import send_case_study_notification


class Command(BaseCommand):
    help = 'Send email notification to subscribers about a case study'

    def add_arguments(self, parser):
        parser.add_argument(
            'case_study_id',
            type=int,
            help='ID of the case study page to send notification for'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be sent without actually sending emails'
        )

    def handle(self, *args, **options):
        case_study_id = options['case_study_id']
        dry_run = options['dry_run']
        
        try:
            case_study = CaseStudyPage.objects.get(id=case_study_id)
        except CaseStudyPage.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'✗ Case study with ID {case_study_id} not found'))
            return
        
        if not case_study.live:
            self.stdout.write(self.style.WARNING(f'⚠ Case study "{case_study.title}" is not published'))
            return
        
        from core.models import Subscriber
        subscriber_count = Subscriber.objects.filter(
            is_active=True,
            subscribe_to_case_studies=True
        ).count()
        
        self.stdout.write(f'Case Study: {case_study.title}')
        self.stdout.write(f'Subscribers: {subscriber_count}')
        
        if dry_run:
            self.stdout.write(self.style.WARNING('DRY RUN - No emails will be sent'))
            return
        
        self.stdout.write('Sending emails...')
        sent_count = send_case_study_notification(case_study)
        
        if sent_count > 0:
            self.stdout.write(self.style.SUCCESS(f'✓ Successfully sent {sent_count} email(s)'))
        else:
            self.stdout.write(self.style.WARNING('No emails were sent'))
