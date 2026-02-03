from django.db import models
from django.core.exceptions import ValidationError
from django.utils import timezone
from wagtail.models import Page, Orderable
from wagtail.fields import StreamField, RichTextField
from wagtail.admin.panels import FieldPanel, PageChooserPanel, InlinePanel
from wagtail.search import index
from wagtail.images.models import Image
from modelcluster.fields import ParentalKey
from modelcluster.models import ClusterableModel

from .blocks import (
    HeroBlock, RichTextSectionBlock, MetricsBlock, 
    GalleryBlock, RevealCardsBlock, SlidesBlock,
    ImageBlock, VideoBlock, QuoteBlock,
    CodeBlock, SpacerBlock, DividerBlock, ButtonBlock,
    ColumnsBlock, AccordionBlock, EmbedBlock, SectionBlock,
    CaseStudiesCarouselBlock, HomepageHeroBlock
)


class HomePage(Page):
    """Main homepage."""
    
    body = StreamField([
        ('homepage_hero', HomepageHeroBlock()),
        ('hero', HeroBlock()),
        ('case_studies_carousel', CaseStudiesCarouselBlock()),
        ('section', SectionBlock()),
        ('rich_text', RichTextSectionBlock()),
        ('image', ImageBlock()),
        ('gallery', GalleryBlock()),
        ('video', VideoBlock()),
        ('quote', QuoteBlock()),
        ('metrics', MetricsBlock()),
        ('reveal_cards', RevealCardsBlock()),
        ('accordion', AccordionBlock()),
        ('code', CodeBlock()),
        ('button', ButtonBlock()),
        ('columns', ColumnsBlock()),
        ('divider', DividerBlock()),
        ('spacer', SpacerBlock()),
        ('embed', EmbedBlock()),
    ], use_json_field=True, blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('body'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('body'),
    ]

    class Meta:
        verbose_name = "Home Page"

    max_count = 1
    parent_page_types = []
    subpage_types = ['core.StandardPage', 'work.WorkIndexPage', 'blog.BlogIndexPage', 'core.ContactPage']


class StandardPage(Page):
    """Generic content page for About, etc."""
    
    intro = models.TextField(blank=True, help_text="Introduction text")
    body = StreamField([
        ('hero', HeroBlock()),
        ('section', SectionBlock()),
        ('rich_text', RichTextSectionBlock()),
        ('image', ImageBlock()),
        ('gallery', GalleryBlock()),
        ('video', VideoBlock()),
        ('quote', QuoteBlock()),
        ('metrics', MetricsBlock()),
        ('reveal_cards', RevealCardsBlock()),
        ('slides', SlidesBlock()),
        ('accordion', AccordionBlock()),
        ('code', CodeBlock()),
        ('button', ButtonBlock()),
        ('columns', ColumnsBlock()),
        ('divider', DividerBlock()),
        ('spacer', SpacerBlock()),
        ('embed', EmbedBlock()),
    ], use_json_field=True, blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('intro'),
        FieldPanel('body'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('intro'),
        index.SearchField('body'),
    ]

    parent_page_types = ['core.HomePage', 'core.StandardPage']
    subpage_types = ['core.StandardPage']


class ContactPage(Page):
    """Contact page with structured info."""
    
    intro = models.TextField(blank=True)
    email = models.EmailField(blank=True)
    phone = models.CharField(max_length=50, blank=True)
    address = models.TextField(blank=True)
    
    body = StreamField([
        ('rich_text', RichTextSectionBlock()),
        ('image', ImageBlock()),
        ('quote', QuoteBlock()),
        ('button', ButtonBlock()),
        ('divider', DividerBlock()),
        ('spacer', SpacerBlock()),
    ], use_json_field=True, blank=True)

    content_panels = Page.content_panels + [
        FieldPanel('intro'),
        FieldPanel('email'),
        FieldPanel('phone'),
        FieldPanel('address'),
        FieldPanel('body'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('intro'),
        index.SearchField('body'),
    ]

    max_count = 1
    parent_page_types = ['core.HomePage']
    subpage_types = []


class MenuItem(models.Model):
    """Navigation menu item."""
    title = models.CharField(max_length=100, help_text="Menu item text")
    link_page = models.ForeignKey(
        'wagtailcore.Page',
        null=True,
        blank=True,
        related_name='+',
        on_delete=models.CASCADE,
        help_text="Link to an internal page"
    )
    link_url = models.CharField(
        max_length=500,
        blank=True,
        help_text="Or link to an external URL"
    )
    open_in_new_tab = models.BooleanField(default=False, help_text="Open link in new tab")
    display_as_button = models.BooleanField(default=False, help_text="Display as a button instead of a link")
    trigger_modal = models.CharField(
        max_length=50,
        blank=True,
        choices=[
            ('', 'None'),
            ('subscribe', 'Subscription Modal'),
        ],
        help_text="Trigger a modal instead of navigation"
    )
    order = models.IntegerField(default=0, help_text="Order in menu (lower numbers appear first)")

    panels = [
        FieldPanel('title'),
        PageChooserPanel('link_page'),
        FieldPanel('link_url'),
        FieldPanel('open_in_new_tab'),
        FieldPanel('display_as_button'),
        FieldPanel('trigger_modal'),
        FieldPanel('order'),
    ]

    class Meta:
        ordering = ['order']
        verbose_name = "Menu Item"
        verbose_name_plural = "Menu Items"

    def __str__(self):
        return self.title

    @property
    def url(self):
        if self.link_page:
            return self.link_page.url
        return self.link_url


class FooterLink(Orderable):
    """Footer link item."""
    footer = ParentalKey(
        'Footer',
        on_delete=models.CASCADE,
        related_name='links'
    )
    title = models.CharField(max_length=100, help_text="Link text")
    link_page = models.ForeignKey(
        'wagtailcore.Page',
        null=True,
        blank=True,
        related_name='+',
        on_delete=models.CASCADE,
        help_text="Link to an internal page"
    )
    link_url = models.CharField(
        max_length=500,
        blank=True,
        help_text="Or link to an external URL"
    )
    open_in_new_tab = models.BooleanField(default=False, help_text="Open link in new tab")

    panels = [
        FieldPanel('title'),
        PageChooserPanel('link_page'),
        FieldPanel('link_url'),
        FieldPanel('open_in_new_tab'),
    ]

    class Meta:
        ordering = ['sort_order']
        verbose_name = "Footer Link"
        verbose_name_plural = "Footer Links"

    def __str__(self):
        return self.title

    @property
    def url(self):
        if self.link_page:
            return self.link_page.url
        return self.link_url


class Footer(ClusterableModel):
    """Site footer configuration."""
    
    site = models.OneToOneField(
        'sites.Site',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='footer'
    )
    
    footer_content = RichTextField(
        blank=True,
        help_text="Main footer content/text"
    )
    
    copyright_text = models.CharField(
        max_length=255,
        blank=True,
        help_text="Copyright text (e.g., '© 2024 Your Name. All rights reserved.')"
    )
    
    panels = [
        FieldPanel('site'),
        FieldPanel('footer_content'),
        InlinePanel('links', label="Footer Links"),
        FieldPanel('copyright_text'),
    ]
    
    class Meta:
        verbose_name = "Footer"
        verbose_name_plural = "Footers"
    
    def __str__(self):
        if self.site:
            return f"Footer for {self.site.domain}"
        return "Footer"


class Subscriber(models.Model):
    """Newsletter subscriber."""
    email = models.EmailField(unique=True, help_text="Subscriber email address")
    subscribed_at = models.DateTimeField(auto_now_add=True)
    is_active = models.BooleanField(default=True, help_text="Active subscription")
    subscribe_to_blog = models.BooleanField(default=True, help_text="Subscribe to blog posts")
    subscribe_to_case_studies = models.BooleanField(default=True, help_text="Subscribe to case studies")
    
    panels = [
        FieldPanel('email'),
        FieldPanel('is_active'),
        FieldPanel('subscribe_to_blog'),
        FieldPanel('subscribe_to_case_studies'),
    ]
    
    class Meta:
        verbose_name = "Subscriber"
        verbose_name_plural = "Subscribers"
        ordering = ['-subscribed_at']
    
    def __str__(self):
        return self.email


class EmailCampaign(models.Model):
    """Email campaign to send notifications from the CMS."""

    CAMPAIGN_TYPES = [
        ('case_study', 'Case Study'),
        ('blog_post', 'Blog Post'),
    ]

    STATUS_CHOICES = [
        ('draft', 'Draft'),
        ('sent', 'Sent'),
        ('failed', 'Failed'),
    ]

    title = models.CharField(max_length=255, help_text="Campaign title")
    campaign_type = models.CharField(max_length=50, choices=CAMPAIGN_TYPES)
    page = models.ForeignKey(
        'wagtailcore.Page',
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text="Select the page to notify subscribers about"
    )
    send_now = models.BooleanField(
        default=False,
        help_text="Send immediately after saving"
    )
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='draft')
    sent_at = models.DateTimeField(null=True, blank=True)
    sent_count = models.PositiveIntegerField(default=0)
    last_error = models.TextField(blank=True)

    panels = [
        FieldPanel('title'),
        FieldPanel('campaign_type'),
        PageChooserPanel('page', page_type=['work.CaseStudyPage', 'blog.BlogPage']),
        FieldPanel('send_now'),
    ]

    class Meta:
        verbose_name = "Email Campaign"
        verbose_name_plural = "Email Campaigns"
        ordering = ['-sent_at', '-id']

    def __str__(self):
        return self.title

    def clean(self):
        super().clean()
        if not self.page:
            return

        page = self.page.specific
        from work.models import CaseStudyPage
        from blog.models import BlogPage

        if self.campaign_type == 'case_study' and not isinstance(page, CaseStudyPage):
            raise ValidationError({'page': 'Please select a Case Study page for this campaign type.'})
        if self.campaign_type == 'blog_post' and not isinstance(page, BlogPage):
            raise ValidationError({'page': 'Please select a Blog Post page for this campaign type.'})

    def save(self, *args, **kwargs):
        super().save(*args, **kwargs)

        if getattr(self, '_processing_send', False):
            return

        if self.send_now and self.page and self.status != 'sent':
            self._processing_send = True
            try:
                page = self.page.specific
                from core.email_utils import send_case_study_notification, send_blog_post_notification

                if self.campaign_type == 'case_study':
                    sent_count = send_case_study_notification(page)
                else:
                    sent_count = send_blog_post_notification(page)

                self.status = 'sent'
                self.sent_at = timezone.now()
                self.sent_count = sent_count
                self.last_error = ''
            except Exception as exc:
                self.status = 'failed'
                self.last_error = str(exc)
            finally:
                self.send_now = False
                super().save(update_fields=[
                    'status',
                    'sent_at',
                    'sent_count',
                    'last_error',
                    'send_now'
                ])
                self._processing_send = False


class SiteSettings(models.Model):
    """Site-wide settings for logo and branding."""
    
    site = models.OneToOneField(
        'sites.Site',
        null=True,
        blank=True,
        on_delete=models.CASCADE,
        related_name='settings'
    )
    
    site_logo = models.ForeignKey(
        Image,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text="Logo displayed in navigation bar"
    )
    
    site_name = models.CharField(
        max_length=255,
        default='My Portfolio',
        help_text="Site name displayed in navigation bar"
    )
    
    panels = [
        FieldPanel('site'),
        FieldPanel('site_logo'),
        FieldPanel('site_name'),
    ]
    
    class Meta:
        verbose_name = "Site Settings"
        verbose_name_plural = "Site Settings"
    
    def __str__(self):
        return "Site Settings"