from django.core.management.base import BaseCommand
from blog.models import BlogPage
from core.email_utils import send_blog_post_notification


class Command(BaseCommand):
    help = 'Send email notification to subscribers about a blog post'

    def add_arguments(self, parser):
        parser.add_argument(
            'post_id',
            type=int,
            help='ID of the blog post page to send notification for'
        )
        parser.add_argument(
            '--dry-run',
            action='store_true',
            help='Show what would be sent without actually sending emails'
        )

    def handle(self, *args, **options):
        post_id = options['post_id']
        dry_run = options['dry_run']
        
        try:
            post = BlogPage.objects.get(id=post_id)
        except BlogPage.DoesNotExist:
            self.stdout.write(self.style.ERROR(f'✗ Blog post with ID {post_id} not found'))
            return
        
        if not post.live:
            self.stdout.write(self.style.WARNING(f'⚠ Blog post "{post.title}" is not published'))
            return
        
        from core.models import Subscriber
        subscriber_count = Subscriber.objects.filter(
            is_active=True,
            subscribe_to_blog=True
        ).count()
        
        self.stdout.write(f'Blog Post: {post.title}')
        self.stdout.write(f'Subscribers: {subscriber_count}')
        
        if dry_run:
            self.stdout.write(self.style.WARNING('DRY RUN - No emails will be sent'))
            return
        
        self.stdout.write('Sending emails...')
        sent_count = send_blog_post_notification(post)
        
        if sent_count > 0:
            self.stdout.write(self.style.SUCCESS(f'✓ Successfully sent {sent_count} email(s)'))
        else:
            self.stdout.write(self.style.WARNING('No emails were sent'))
