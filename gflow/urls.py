from django.contrib import admin
from django.urls import path, include
def trigger_error(request):
    division_by_zero = 1 / 0
from django.conf import settings
from django.conf.urls.static import static
from django.views.i18n import set_language

urlpatterns = [
    path('i18n/setlang/', set_language, name='set_language'),
    path('admin/', admin.site.urls),
    path('', include('core.urls')),
    path('sentry-debug/', trigger_error),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    

admin.site.site_header = "G-Flow Administration"
admin.site.site_title = "G-Flow Admin"
admin.site.index_title = "Tableau de bord"
