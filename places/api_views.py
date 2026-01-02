from rest_framework import viewsets
from rest_framework.decorators import api_view
from rest_framework.response import Response
from django.db.models import Q
from .models import Category, Place
from .serializers import CategorySerializer, PlaceSerializer

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class PlaceViewSet(viewsets.ModelViewSet):
    queryset = Place.objects.all()
    serializer_class = PlaceSerializer
    def get_queryset(self):
        qs = super().get_queryset()
        category = self.request.query_params.get('category')
        q = self.request.query_params.get('q')
        fuel = self.request.query_params.get('fuel')
        sort = self.request.query_params.get('sort')
        if category:
            qs = qs.filter(category__slug=category)
        if q:
            qs = qs.filter(Q(name__icontains=q)|Q(address__icontains=q)|Q(region__icontains=q))
        if fuel:
            qs = qs.filter(details__icontains=fuel)
        if sort == 'rating_desc':
            qs = sorted(qs, key=lambda s: (s.average_rating() or 0), reverse=True)
        return qs

@api_view(['GET'])
def search_places(request):
    q = request.GET.get('q','')
    cat = request.GET.get('category','')
    qs = Place.objects.all()
    if cat:
        qs = qs.filter(category__slug=cat)
    if q:
        qs = qs.filter(Q(name__icontains=q)|Q(address__icontains=q)|Q(region__icontains=q))
    serializer = PlaceSerializer(qs, many=True)
    return Response(serializer.data)
