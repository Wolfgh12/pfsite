from django.contrib import admin
from django.urls import path, include, re_path
from django.conf import settings
from django.views.static import serve
from courses.views import service_worker_view

urlpatterns = [
    path('admin/', admin.site.urls),
    path('sw.js', service_worker_view, name='service_worker'),
    path('', include('courses.urls')),
    re_path(r'^media/(?P<path>.*)$', serve, {'document_root': settings.MEDIA_ROOT}),
]