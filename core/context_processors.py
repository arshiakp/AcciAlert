from django.conf import settings

def global_data(request):
    """
    Context processor to make global settings or common data 
    available to all templates.
    """
    return {
        'SITE_NAME': 'AcciAlert',
    }
