from django import template
from django.contrib.sites.models import Site

register = template.Library()


def get_site_settings():
    """Get site settings object from database"""
    from core.models import SiteSettings
    try:
        current_site = Site.objects.get_current()
        settings = SiteSettings.objects.get(site=current_site)
        return settings
    except:
        return None


def get_footer():
    """Get footer object from database"""
    from core.models import Footer
    try:
        current_site = Site.objects.get_current()
        footer = Footer.objects.get(site=current_site)
        return footer
    except:
        return None


@register.simple_tag(takes_context=True)
def get_site_settings_obj(context):
    """Get site settings object"""
    return get_site_settings()


@register.simple_tag(takes_context=True)
def get_footer_obj(context):
    """Get footer object"""
    return get_footer()


@register.simple_tag(takes_context=True)
def site_logo(context):
    """Get site logo"""
    settings = get_site_settings()
    return settings.site_logo if settings else None


@register.simple_tag(takes_context=True)
def site_name(context):
    """Get site name"""
    settings = get_site_settings()
    return settings.site_name if settings else 'My Portfolio'


@register.simple_tag(takes_context=True)
def footer_content(context):
    """Get footer content"""
    footer = get_footer()
    return footer.footer_content if footer else ''


@register.simple_tag(takes_context=True)
def footer_links(context):
    """Get footer links"""
    footer = get_footer()
    return footer.links.all() if footer else []


@register.simple_tag(takes_context=True)
def footer_copyright(context):
    """Get footer copyright text"""
    footer = get_footer()
    return footer.copyright_text if footer else ''
