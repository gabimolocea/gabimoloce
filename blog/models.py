from django.db import models
from wagtail.models import Page
from wagtail.fields import StreamField
from wagtail.admin.panels import FieldPanel
from wagtail.search import index

from core.blocks import (
    HeroBlock, RichTextSectionBlock, MetricsBlock,
    GalleryBlock, RevealCardsBlock, SlidesBlock,
    ImageBlock, VideoBlock, QuoteBlock,
    CodeBlock, SpacerBlock, DividerBlock, ButtonBlock,
    ColumnsBlock, AccordionBlock, EmbedBlock, SectionBlock
)


class BlogIndexPage(Page):
    """Listing page for blog posts."""
    
    intro = models.TextField(blank=True, help_text="Introduction to the blog")

    content_panels = Page.content_panels + [
        FieldPanel('intro'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('intro'),
    ]

    max_count = 1
    parent_page_types = ['core.HomePage']
    subpage_types = ['blog.BlogPage']

    def get_context(self, request):
        context = super().get_context(request)
        context['posts'] = BlogPage.objects.live().child_of(self).order_by('-first_published_at')
        return context


class BlogPage(Page):
    """Individual blog post / article."""
    
    date = models.DateField("Post date")
    intro = models.TextField(blank=True, help_text="Post introduction")
    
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
        FieldPanel('date'),
        FieldPanel('intro'),
        FieldPanel('body'),
    ]

    search_fields = Page.search_fields + [
        index.SearchField('intro'),
        index.SearchField('body'),
    ]

    parent_page_types = ['blog.BlogIndexPage']
    subpage_types = []
