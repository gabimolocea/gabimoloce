from django import template
from core.models import MenuItem

register = template.Library()


@register.simple_tag()
def get_menu_items():
    """Return all menu items ordered by their order field."""
    return MenuItem.objects.all()
