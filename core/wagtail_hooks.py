from wagtail.snippets.models import register_snippet
from wagtail.snippets.views.snippets import SnippetViewSet

from .models import MenuItem, SiteSettings, Footer, Subscriber, EmailCampaign


class MenuItemViewSet(SnippetViewSet):
    model = MenuItem
    icon = "list-ul"
    menu_label = "Navigation Menu"
    menu_order = 200
    add_to_settings_menu = False
    list_display = ["title", "link_page", "link_url", "display_as_button", "trigger_modal", "order"]
    ordering = ["order"]


register_snippet(MenuItemViewSet)


class SiteSettingsViewSet(SnippetViewSet):
    model = SiteSettings
    icon = "cog"
    menu_label = "Site Settings"
    menu_order = 300
    add_to_settings_menu = True


register_snippet(SiteSettingsViewSet)


class FooterViewSet(SnippetViewSet):
    model = Footer
    icon = "doc-full"
    menu_label = "Footer"
    menu_order = 400
    add_to_settings_menu = True


register_snippet(FooterViewSet)


class SubscriberViewSet(SnippetViewSet):
    model = Subscriber
    icon = "mail"
    menu_label = "Subscribers"
    menu_order = 500
    add_to_settings_menu = False
    list_display = ["email", "subscribed_at", "is_active", "subscribe_to_blog", "subscribe_to_case_studies"]
    list_filter = ["is_active", "subscribe_to_blog", "subscribe_to_case_studies"]
    search_fields = ["email"]
    ordering = ["-subscribed_at"]


register_snippet(SubscriberViewSet)


class EmailCampaignViewSet(SnippetViewSet):
    model = EmailCampaign
    icon = "mail"
    menu_label = "Email Campaigns"
    menu_order = 600
    add_to_settings_menu = False
    list_display = ["title", "campaign_type", "status", "sent_at", "sent_count"]
    list_filter = ["campaign_type", "status"]
    search_fields = ["title"]
    ordering = ["-sent_at", "-id"]


register_snippet(EmailCampaignViewSet)
