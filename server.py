import os
import sys
from django.conf import settings
from django.core.management import execute_from_command_line
from django.http import HttpResponse

BASE_DIR = os.path.dirname(os.path.abspath(__file__))

# Configure minimal Django settings directly inline
if not settings.configured:
    settings.configure(
        DEBUG=True,
        SECRET_KEY='shivansh_portfolio_secure_key',
        ROOT_URLCONF=__name__,
        TEMPLATES=[{
            'BACKEND': 'django.template.backends.django.DjangoTemplates',
            'DIRS': [BASE_DIR], # Search templates directly in your current folder
        }],
    )

# Controller view to read and send back files out of your flat directory
def index_view(request):
    with open(os.path.join(BASE_DIR, 'index.html'), 'r', encoding='utf-8') as f:
        return HttpResponse(f.read(), content_type='text/html')

def css_view(request):
    with open(os.path.join(BASE_DIR, 'style.css'), 'r', encoding='utf-8') as f:
        return HttpResponse(f.read(), content_type='text/css')

def js_view(request):
    with open(os.path.join(BASE_DIR, 'main.js'), 'r', encoding='utf-8') as f:
        return HttpResponse(f.read(), content_type='application/javascript')

# Route Mappings
from django.urls import path
urlpatterns = [
    path('', index_view),
    path('style.css', css_view),
    path('main.js', js_view),
]

if __name__ == '__main__':
    # Starts your standard development server automatically
    execute_from_command_line([sys.argv[0], 'runserver', '127.0.0.1:8000'])