from django.urls import path, include
from rest_framework import routers
from . import api_views
router = routers.DefaultRouter()
router.register('categories', api_views.CategoryViewSet)
router.register('places', api_views.PlaceViewSet, basename='place')
urlpatterns = [
    path('', include(router.urls)),
    path('search/', api_views.search_places, name='api_search'),
]
