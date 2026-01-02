from rest_framework import serializers
from .models import Category, Place, Rating, Price
class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category; fields = '__all__'
class PriceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Price; fields = '__all__'
class RatingSerializer(serializers.ModelSerializer):
    class Meta:
        model = Rating; fields = '__all__'
class PlaceSerializer(serializers.ModelSerializer):
    prices = PriceSerializer(many=True, read_only=True)
    average_rating = serializers.SerializerMethodField()
    class Meta:
        model = Place; fields = ['id','category','name','region','district','address','latitude','longitude','details','average_rating','prices']
    def get_average_rating(self,obj):
        return obj.average_rating()
