# Email Newsletter System

Complete email notification system for sending updates to subscribers about new blog posts and case studies.

## Components

### 1. Email Templates
- **HTML templates** (`templates/emails/*.html`): Beautiful, responsive email designs
- **Plain text templates** (`templates/emails/*.txt`): Fallback for email clients that don't support HTML
- **Base template** (`templates/emails/base.html`): Shared layout for all emails

### 2. Email Utilities (`core/email_utils.py`)
- `send_case_study_notification(case_study)`: Send emails to case study subscribers
- `send_blog_post_notification(post)`: Send emails to blog post subscribers
- `send_test_email(email, type)`: Send test emails to verify configuration

### 3. Management Commands
All commands are run from the terminal:

#### Send Test Email
```bash
python manage.py send_test_email your-email@example.com
python manage.py send_test_email your-email@example.com --type blog_post
```

#### Notify Subscribers About Case Study
```bash
# Dry run (see what would be sent without sending)
python manage.py notify_case_study 123 --dry-run

# Actually send emails
python manage.py notify_case_study 123
```

#### Notify Subscribers About Blog Post
```bash
# Dry run
python manage.py notify_blog_post 456 --dry-run

# Actually send emails
python manage.py notify_blog_post 456
```

## Email Configuration

### Development (Console Backend)
Currently configured in `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.console.EmailBackend'
```
Emails print to the console/terminal instead of actually sending.

### Production (SMTP)

#### Option 1: Gmail
1. Create an App Password:
   - Go to Google Account Settings
   - Security → 2-Step Verification
   - App passwords → Generate new
   
2. Update `settings.py`:
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.gmail.com'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-email@gmail.com'
EMAIL_HOST_PASSWORD = 'your-app-password'  # 16-character app password
DEFAULT_FROM_EMAIL = 'your-email@gmail.com'
```

#### Option 2: SendGrid
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.sendgrid.net'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'apikey'
EMAIL_HOST_PASSWORD = 'your-sendgrid-api-key'
DEFAULT_FROM_EMAIL = 'noreply@yourdomain.com'
```

#### Option 3: Mailgun
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'smtp.mailgun.org'
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'postmaster@your-domain.mailgun.org'
EMAIL_HOST_PASSWORD = 'your-mailgun-password'
DEFAULT_FROM_EMAIL = 'noreply@yourdomain.com'
```

#### Option 4: Amazon SES
```python
EMAIL_BACKEND = 'django.core.mail.backends.smtp.EmailBackend'
EMAIL_HOST = 'email-smtp.us-east-1.amazonaws.com'  # Your region
EMAIL_PORT = 587
EMAIL_USE_TLS = True
EMAIL_HOST_USER = 'your-ses-smtp-username'
EMAIL_HOST_PASSWORD = 'your-ses-smtp-password'
DEFAULT_FROM_EMAIL = 'noreply@yourdomain.com'
```

## Usage Examples

### 1. Test Email Configuration
```bash
# Send a test case study email
python manage.py send_test_email admin@example.com --type case_study

# Send a test blog post email  
python manage.py send_test_email admin@example.com --type blog_post
```

### 2. Send Notification for New Case Study
```bash
# Find the case study ID in Wagtail admin
# Then run:
python manage.py notify_case_study 5
```

### 3. Send Notification for New Blog Post
```bash
# Find the blog post ID in Wagtail admin
# Then run:
python manage.py notify_blog_post 10
```

### 4. Use in Python Code
```python
from work.models import CaseStudyPage
from core.email_utils import send_case_study_notification

# Get a case study
case_study = CaseStudyPage.objects.get(id=5)

# Send notification
sent_count = send_case_study_notification(case_study)
print(f"Sent to {sent_count} subscribers")
```

## Automatic Notifications (Optional)

You can automatically send emails when content is published by adding signals:

Create `core/signals.py`:
```python
from django.db.models.signals import post_save
from django.dispatch import receiver
from wagtail.models import PageRevision
from work.models import CaseStudyPage
from blog.models import BlogPostPage
from core.email_utils import send_case_study_notification, send_blog_post_notification

@receiver(post_save, sender=PageRevision)
def send_notification_on_publish(sender, instance, **kwargs):
    if not instance.approved_go_live_at:
        return
        
    page = instance.page.specific
    
    # Send notification for case studies
    if isinstance(page, CaseStudyPage) and page.live:
        send_case_study_notification(page)
    
    # Send notification for blog posts
    elif isinstance(page, BlogPostPage) and page.live:
        send_blog_post_notification(page)
```

Then register in `core/apps.py`:
```python
from django.apps import AppConfig

class CoreConfig(AppConfig):
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'core'

    def ready(self):
        import core.signals
```

## Email Templates Customization

Edit the HTML templates in `templates/emails/`:
- `base.html` - Main layout and styling
- `new_case_study.html` - Case study notification template
- `new_blog_post.html` - Blog post notification template

Edit the plain text versions in `templates/emails/`:
- `new_case_study.txt` - Plain text case study notification
- `new_blog_post.txt` - Plain text blog post notification

## Unsubscribe

Subscribers can unsubscribe via the link in every email:
- URL format: `/unsubscribe/<subscriber_id>/`
- Confirmation page shown before unsubscribing
- Success page shown after unsubscribing

## Monitoring Subscribers

View and manage subscribers in Wagtail admin:
- Go to **Snippets → Subscribers**
- View all subscribers
- Filter by active/inactive status
- Search by email
- Edit preferences manually

## Tips

1. **Always test first**: Use `send_test_email` to verify your configuration
2. **Use dry-run**: Use `--dry-run` flag to preview without sending
3. **Check subscriber count**: Commands show how many subscribers will receive the email
4. **Monitor bounces**: Most SMTP services provide bounce tracking
5. **Rate limiting**: Be aware of your email provider's sending limits

## Troubleshooting

### Emails not sending
1. Check email settings in `settings.py`
2. Verify SMTP credentials
3. Check if subscribers exist and are active
4. Look for errors in console/logs

### Test email works but notifications don't
1. Verify page is published (`live=True`)
2. Check subscriber preferences match content type
3. Ensure subscribers are active (`is_active=True`)

### Gmail blocking emails
1. Use App Password instead of regular password
2. Enable "Less secure app access" (not recommended)
3. Or use a dedicated email service like SendGrid
