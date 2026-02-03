from django.db import models
from wagtail.models import Page
from wagtail.fields import StreamField
from wagtail.admin.panels import FieldPanel
from wagtail.search import index
from wagtail.images.models import Image

from work.widgets import ColorPickerWidget
from core.blocks import (
    HeroBlock, RichTextSectionBlock, MetricsBlock,
    GalleryBlock, RevealCardsBlock, SlidesBlock,
    ImageBlock, VideoBlock, QuoteBlock,
    CodeBlock, SpacerBlock, DividerBlock, ButtonBlock,
    ColumnsBlock, AccordionBlock, EmbedBlock, SectionBlock
)


class WorkIndexPage(Page):
    """Listing page for all case studies."""
    
    intro = models.TextField(blank=True, help_text="Introduction to your work")

    content_panels = Page.content_panels + [
        FieldPanel('intro'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('intro'),
    ]

    max_count = 1
    parent_page_types = ['core.HomePage']
    subpage_types = ['work.CaseStudyPage']

    def get_context(self, request):
        context = super().get_context(request)
        context['case_studies'] = CaseStudyPage.objects.live().child_of(self).order_by('-first_published_at')
        return context


class CaseStudyPage(Page):
    """Individual case study / work page."""
    
    short_title = models.CharField(max_length=100, blank=True, help_text="Short version of the title for display")
    tagline = models.CharField(max_length=255, blank=True)
    category = models.CharField(max_length=100, blank=True, help_text="e.g., 'Branding', 'Web Design', 'Mobile App'")
    read_time = models.PositiveIntegerField(default=5, help_text="Estimated reading time in minutes")
    thumbnail = models.ForeignKey(
        Image,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text="Featured image for the case study"
    )
    logo = models.ForeignKey(
        Image,
        null=True,
        blank=True,
        on_delete=models.SET_NULL,
        related_name='+',
        help_text="Optional logo for the client/project"
    )
    thumbnail_background_color = models.CharField(
        max_length=7,
        default='#3B82F6',
        help_text="Color for thumbnail gradient background"
    )
    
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
    ], use_json_field=True)

    content_panels = Page.content_panels + [
        FieldPanel('short_title'),
        FieldPanel('tagline'),
        FieldPanel('category'),
        FieldPanel('read_time'),
        FieldPanel('thumbnail'),
        FieldPanel('logo'),
        FieldPanel('thumbnail_background_color', widget=ColorPickerWidget()),
        FieldPanel('body'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('short_title'),
        index.SearchField('tagline'),
        index.SearchField('category'),
        index.SearchField('body'),
    ]

    parent_page_types = ['work.WorkIndexPage']
    subpage_types = []

    def get_context(self, request):
        context = super().get_context(request)
        # Get siblings for prev/next navigation
        siblings = CaseStudyPage.objects.live().sibling_of(self)
        context['prev_case'] = siblings.filter(path__lt=self.path).order_by('-path').first()
        context['next_case'] = siblings.filter(path__gt=self.path).order_by('path').first()
        return context
