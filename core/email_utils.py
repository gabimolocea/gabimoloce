from django.core.mail import EmailMultiAlternatives
from django.template.loader import render_to_string
from django.contrib.sites.models import Site
from django.conf import settings

from core.models import Subscriber


def get_site_domain():
    """Get the current site domain with protocol."""
    try:
        site = Site.objects.get_current()
        protocol = 'https' if not settings.DEBUG else 'http'
        return f"{protocol}://{site.domain}"
    except:
        return settings.WAGTAILADMIN_BASE_URL or 'http://localhost:8000'


def get_site_name():
    """Get the current site name."""
    try:
        from core.models import SiteSettings
        current_site = Site.objects.get_current()
        site_settings = SiteSettings.objects.get(site=current_site)
        return site_settings.site_name
    except:
        return settings.WAGTAIL_SITE_NAME


def send_case_study_notification(case_study):
    """
    Send email notification to subscribers about a new case study.
    
    Args:
        case_study: CaseStudyPage instance
    
    Returns:
        int: Number of emails sent
    """
    # Get active subscribers who want case study updates
    subscribers = Subscriber.objects.filter(
        is_active=True,
        subscribe_to_case_studies=True
    )
    
    if not subscribers.exists():
        return 0
    
    domain = get_site_domain()
    site_name = get_site_name()
    sent_count = 0
    
    for subscriber in subscribers:
        # Generate unsubscribe URL (you can implement this view later)
        unsubscribe_url = f"{domain}/unsubscribe/{subscriber.id}/"
        
        context = {
            'case_study': case_study,
            'domain': domain,
            'site_name': site_name,
            'unsubscribe_url': unsubscribe_url,
        }
        
        # Render email templates
        subject = f"New Case Study: {case_study.title}"
        text_content = render_to_string('emails/new_case_study.txt', context)
        html_content = render_to_string('emails/new_case_study.html', context)
        
        # Send email
        try:
            msg = EmailMultiAlternatives(
                subject=subject,
                body=text_content,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[subscriber.email]
            )
            msg.attach_alternative(html_content, "text/html")
            msg.send()
            sent_count += 1
        except Exception as e:
            # Log error (you can use proper logging here)
            print(f"Failed to send email to {subscriber.email}: {str(e)}")
            continue
    
    return sent_count


def send_blog_post_notification(post):
    """
    Send email notification to subscribers about a new blog post.
    
    Args:
        post: BlogPage instance
    
    Returns:
        int: Number of emails sent
    """
    # Get active subscribers who want blog post updates
    subscribers = Subscriber.objects.filter(
        is_active=True,
        subscribe_to_blog=True
    )
    
    if not subscribers.exists():
        return 0
    
    domain = get_site_domain()
    site_name = get_site_name()
    sent_count = 0
    
    for subscriber in subscribers:
        # Generate unsubscribe URL
        unsubscribe_url = f"{domain}/unsubscribe/{subscriber.id}/"
        
        context = {
            'post': post,
            'domain': domain,
            'site_name': site_name,
            'unsubscribe_url': unsubscribe_url,
        }
        
        # Render email templates
        subject = f"New Blog Post: {post.title}"
        text_content = render_to_string('emails/new_blog_post.txt', context)
        html_content = render_to_string('emails/new_blog_post.html', context)
        
        # Send email
        try:
            msg = EmailMultiAlternatives(
                subject=subject,
                body=text_content,
                from_email=settings.DEFAULT_FROM_EMAIL,
                to=[subscriber.email]
            )
            msg.attach_alternative(html_content, "text/html")
            msg.send()
            sent_count += 1
        except Exception as e:
            # Log error
            print(f"Failed to send email to {subscriber.email}: {str(e)}")
            continue
    
    return sent_count


def send_test_email(email_address, content_type='case_study', page=None):
    """
    Send a test email to verify email configuration.
    
    Args:
        email_address: Recipient email address
        content_type: 'case_study' or 'blog_post'
        page: Optional page instance to use for the test
    
    Returns:
        bool: True if successful, False otherwise
    """
    domain = get_site_domain()
    site_name = get_site_name()
    
    if content_type == 'case_study':
        if page is None:
            # Create mock data for testing
            from types import SimpleNamespace
            page = SimpleNamespace(
                title='Test Case Study',
                intro='This is a test case study notification.',
                url='/test/',
                thumbnail=None,
                tags=SimpleNamespace(all=lambda: [])
            )
        
        template_html = 'emails/new_case_study.html'
        template_txt = 'emails/new_case_study.txt'
        subject = f"[TEST] New Case Study: {page.title}"
        context_key = 'case_study'
    else:
        if page is None:
            from types import SimpleNamespace
            from django.utils import timezone
            page = SimpleNamespace(
                title='Test Blog Post',
                intro='This is a test blog post notification.',
                url='/test/',
                date=timezone.now().date()
            )
        
        template_html = 'emails/new_blog_post.html'
        template_txt = 'emails/new_blog_post.txt'
        subject = f"[TEST] New Blog Post: {page.title}"
        context_key = 'post'
    
    context = {
        context_key: page,
        'domain': domain,
        'site_name': site_name,
        'unsubscribe_url': f"{domain}/unsubscribe/test/",
    }
    
    try:
        text_content = render_to_string(template_txt, context)
        html_content = render_to_string(template_html, context)
        
        msg = EmailMultiAlternatives(
            subject=subject,
            body=text_content,
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[email_address]
        )
        msg.attach_alternative(html_content, "text/html")
        msg.send()
        return True
    except Exception as e:
        print(f"Failed to send test email: {str(e)}")
        return False
