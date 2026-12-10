from apps.plast4ce.demo_content import LOCATIONS_LINE, PORTAL_URL, SITE_NAME, TAGLINE


def site(request):
    return {
        'site_name': SITE_NAME,
        'division_tagline': TAGLINE,
        'portal_url': PORTAL_URL,
        'locations_line': LOCATIONS_LINE,
    }