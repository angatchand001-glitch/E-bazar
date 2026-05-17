from .models import *


def setting(request):
    context = {
        'data':SiteInfo.objects.last()
    }
    return context