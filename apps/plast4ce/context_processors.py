from apps.plast4ce.demo_content import BRAND_LOCKUP_TAGLINE, PORTAL_URL, SITE_NAME, TAGLINE


def site(request):
    return {
        'site_name': SITE_NAME,
        'division_tagline': TAGLINE,
        'brand_lockup_tagline': BRAND_LOCKUP_TAGLINE,
        'portal_url': PORTAL_URL,
    }
