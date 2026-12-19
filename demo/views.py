from django.http import JsonResponse


def health(request):
    return JsonResponse({'status': 'ok', 'app': 'django-starter'})
