from django.contrib import admin
from django.urls import path, include
urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('places.urls')),
    path('api/', include('places.api_urls')),
]
