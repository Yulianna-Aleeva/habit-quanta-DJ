from django.conf import settings
from django.conf.urls.static import static
from django.contrib import admin
from django.urls import include, path

from habits.views import archive_page, index_page, service_worker

urlpatterns = [
    path('', index_page, name='index'),
    path('archive/', archive_page, name='archive'),
    path('service-worker.js', service_worker, name='service_worker'),
    path('admin/', admin.site.urls),
    path('api/', include('habits.urls')),
    path('api/users/', include('users.urls')),
]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
