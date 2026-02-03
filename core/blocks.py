from wagtail.blocks import (
    StructBlock, CharBlock, TextBlock, RichTextBlock as WagtailRichTextBlock,
    ListBlock, StreamBlock, IntegerBlock, URLBlock, ChoiceBlock, BooleanBlock, PageChooserBlock
)
from wagtail.images.blocks import ImageChooserBlock
from wagtail.embeds.blocks import EmbedBlock as WagtailEmbedBlock


class HeroBlock(StructBlock):
    """Hero section with title, subtitle and tags."""
    title = CharBlock(required=True, max_length=255)
    subtitle = TextBlock(required=False)
    tags = ListBlock(CharBlock(max_length=50), required=False, label="Tags")

    class Meta:
        template = 'blocks/hero_block.html'
        icon = 'title'
        label = 'Hero'


class RichTextSectionBlock(StructBlock):
    """Rich text content section."""
    heading = CharBlock(required=False, max_length=255, help_text="Optional section heading")
    content = WagtailRichTextBlock(required=True)

    class Meta:
        template = 'blocks/rich_text_section_block.html'
        icon = 'doc-full'
        label = 'Rich Text Section'


class MetricBlock(StructBlock):
    """Single metric with label and value."""
    label = CharBlock(max_length=100)
    value = CharBlock(max_length=100)


class MetricsBlock(StructBlock):
    """Multiple metrics display."""
    heading = CharBlock(required=False, max_length=255)
    metrics = ListBlock(MetricBlock())

    class Meta:
        template = 'blocks/metrics_block.html'
        icon = 'list-ul'
        label = 'Metrics'


class GalleryImageBlock(StructBlock):
    """Single image with caption."""
    image = ImageChooserBlock()
    caption = CharBlock(required=False, max_length=255)


class GalleryBlock(StructBlock):
    """Image gallery with captions."""
    heading = CharBlock(required=False, max_length=255)
    images = ListBlock(GalleryImageBlock())

    class Meta:
        template = 'blocks/gallery_block.html'
        icon = 'image'
        label = 'Gallery'


class RevealCardBlock(StructBlock):
    """Single expandable card."""
    title = CharBlock(max_length=255)
    summary = TextBlock(required=False, help_text="Short preview text")
    details = WagtailRichTextBlock(help_text="Full content shown when expanded")


class RevealCardsBlock(StructBlock):
    """Grid of expandable cards."""
    heading = CharBlock(required=False, max_length=255)
    cards = ListBlock(RevealCardBlock())
    allow_multiple_open = IntegerBlock(
        default=0, 
        min_value=0, 
        max_value=1,
        help_text="0 = accordion mode (one at a time), 1 = allow multiple"
    )

    class Meta:
        template = 'blocks/reveal_cards_block.html'
        icon = 'grip'
        label = 'Reveal Cards'


class SlideBlock(StructBlock):
    """Single slide in a slide deck."""
    title = CharBlock(max_length=255)
    content = WagtailRichTextBlock()
    key_findings = ListBlock(
        CharBlock(max_length=120),
        required=False,
        help_text="Key findings for this slide (used in the progress bar)"
    )
    details = WagtailRichTextBlock(
        required=False,
        help_text="Additional content revealed on tap/click"
    )
    image = ImageChooserBlock(required=False)


class SlidesBlock(StructBlock):
    """Slide deck with navigation."""
    heading = CharBlock(required=False, max_length=255)
    slides = ListBlock(SlideBlock())

    class Meta:
        template = 'blocks/slides_block.html'
        icon = 'arrow-right'
        label = 'Slides'


class ImageBlock(StructBlock):
    """Single image with caption and alignment."""
    image = ImageChooserBlock()
    caption = CharBlock(required=False, max_length=255)
    alt_text = CharBlock(required=False, max_length=255, help_text="Alternative text for accessibility")
    alignment = ChoiceBlock(
        choices=[
            ('left', 'Left'),
            ('center', 'Center'),
            ('right', 'Right'),
            ('full', 'Full Width'),
        ],
        default='center'
    )

    class Meta:
        template = 'blocks/image_block.html'
        icon = 'image'
        label = 'Image'


class VideoBlock(StructBlock):
    """Embedded video from YouTube, Vimeo, etc."""
    video_url = URLBlock(help_text="Enter YouTube, Vimeo, or other video URL")
    caption = CharBlock(required=False, max_length=255)

    class Meta:
        template = 'blocks/video_block.html'
        icon = 'media'
        label = 'Video'


class QuoteBlock(StructBlock):
    """Quote or testimonial."""
    quote = TextBlock()
    attribution = CharBlock(required=False, max_length=255, help_text="Author name")
    role = CharBlock(required=False, max_length=255, help_text="Job title or role")
    show_quotation_marks = BooleanBlock(required=False, default=True)

    class Meta:
        template = 'blocks/quote_block.html'
        icon = 'openquote'
        label = 'Quote'


class CodeBlock(StructBlock):
    """Code snippet with syntax highlighting."""
    language = CharBlock(
        max_length=50, 
        default='python',
        help_text="e.g., python, javascript, html, css"
    )
    code = TextBlock()
    caption = CharBlock(required=False, max_length=255)

    class Meta:
        template = 'blocks/code_block.html'
        icon = 'code'
        label = 'Code'


class SpacerBlock(StructBlock):
    """Vertical spacing."""
    height = ChoiceBlock(
        choices=[
            ('small', 'Small (2rem)'),
            ('medium', 'Medium (4rem)'),
            ('large', 'Large (6rem)'),
        ],
        default='medium'
    )

    class Meta:
        template = 'blocks/spacer_block.html'
        icon = 'horizontalrule'
        label = 'Spacer'


class DividerBlock(StructBlock):
    """Horizontal divider line."""
    style = ChoiceBlock(
        choices=[
            ('solid', 'Solid'),
            ('dashed', 'Dashed'),
            ('dotted', 'Dotted'),
        ],
        default='solid'
    )

    class Meta:
        template = 'blocks/divider_block.html'
        icon = 'horizontalrule'
        label = 'Divider'


class ButtonBlock(StructBlock):
    """Single button or link."""
    text = CharBlock(max_length=100)
    page = PageChooserBlock(required=False, label="Internal Page")
    url = URLBlock(required=False, label="Or External URL")
    style = ChoiceBlock(
        choices=[
            ('primary', 'Primary'),
            ('secondary', 'Secondary'),
            ('outline', 'Outline'),
        ],
        default='primary'
    )
    open_in_new_tab = BooleanBlock(required=False, default=False)

    class Meta:
        template = 'blocks/button_block.html'
        icon = 'pick'
        label = 'Button'


class ColumnBlock(StructBlock):
    """Single column content."""
    content = WagtailRichTextBlock()


class ColumnsBlock(StructBlock):
    """Multi-column layout."""
    columns = ListBlock(ColumnBlock())

    class Meta:
        template = 'blocks/columns_block.html'
        icon = 'grip'
        label = 'Columns'


class AccordionItemBlock(StructBlock):
    """Single accordion item."""
    title = CharBlock(max_length=255)
    content = WagtailRichTextBlock()


class AccordionBlock(StructBlock):
    """Accordion / FAQ section."""
    heading = CharBlock(required=False, max_length=255)
    items = ListBlock(AccordionItemBlock())

    class Meta:
        template = 'blocks/accordion_block.html'
        icon = 'list-ul'
        label = 'Accordion'


class EmbedBlock(StructBlock):
    """Embed external content."""
    url = WagtailEmbedBlock()
    caption = CharBlock(required=False, max_length=255)

    class Meta:
        template = 'blocks/embed_block.html'
        icon = 'code'
        label = 'Embed'


class SectionBlock(StructBlock):
    """Container section that can hold multiple blocks."""
    heading = CharBlock(required=False, max_length=255)
    background = ChoiceBlock(
        choices=[
            ('white', 'White'),
            ('gray', 'Gray'),
            ('primary', 'Primary Blue'),
            ('dark', 'Dark'),
        ],
        default='white',
        help_text="Section background color"
    )
    columns = ChoiceBlock(
        choices=[
            ('1', '1 Column'),
            ('2', '2 Columns'),
            ('3', '3 Columns'),
            ('4', '4 Columns'),
        ],
        default='1',
        help_text="Number of columns"
    )
    content = StreamBlock([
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
    ], required=False)

    class Meta:
        template = 'blocks/section_block.html'
        icon = 'grip'
        label = 'Section Container'


class CaseStudiesCarouselBlock(StructBlock):
    """Carousel displaying case studies."""
    heading = CharBlock(required=False, max_length=255, help_text="Optional heading above carousel")
    case_studies = ListBlock(
        PageChooserBlock(page_type='work.CaseStudyPage'),
        min_num=1,
        help_text="Select case studies to display in the carousel"
    )
    show_all_link = BooleanBlock(required=False, default=True, help_text="Show 'View All' link")

    class Meta:
        template = 'blocks/case_studies_carousel_block.html'
        icon = 'image'
        label = 'Case Studies Carousel'

class HomepageHeroBlock(StructBlock):
    """Homepage hero section with email signup form."""
    heading = CharBlock(required=True, max_length=255, help_text="Main heading text")
    heading_size = ChoiceBlock(
        choices=[
            ('text-4xl', 'Large (4xl)'),
            ('text-5xl', 'Extra Large (5xl)'),
            ('text-6xl', 'XXL (6xl)'),
            ('text-7xl', 'Huge (7xl)'),
        ],
        default='text-5xl',
        help_text="Heading text size"
    )
    heading_color = ChoiceBlock(
        choices=[
            ('text-gray-900', 'Dark Gray'),
            ('text-gray-800', 'Medium Gray'),
            ('text-blue-900', 'Dark Blue'),
            ('text-black', 'Black'),
        ],
        default='text-gray-900',
        help_text="Heading text color"
    )
    subtitle = TextBlock(required=True, help_text="Subtitle/description text")
    button_text = CharBlock(required=False, default='Try for free', max_length=50)
    image = ImageChooserBlock(required=False, help_text="Hero image for the right column")
    show_icons = BooleanBlock(required=False, default=True, help_text="Show decorative icons if no image")

    class Meta:
        template = 'blocks/homepage_hero_block.html'
        icon = 'title'
        label = 'Homepage Hero'