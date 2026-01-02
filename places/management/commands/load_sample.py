from django.core.management.base import BaseCommand
from places.models import Category, Place, Price, Rating

def handle_create():
    fuel, _ = Category.objects.get_or_create(name='Fuel Station', slug='fuel-station', defaults={'filter_schema':['region','district','details.fuel_types','details.is_24h','rating']})
    rest, _ = Category.objects.get_or_create(name='Restaurant', slug='restaurant', defaults={'filter_schema':['region','district','details.meal_types','details.price_range','rating']})
    p1, _ = Place.objects.get_or_create(category=fuel, name='Best Fuel A', region='Tashkent', district='Mirzo Ulugbek', defaults={
        'address':'Main st 1','latitude':41.3,'longitude':69.25,'details':{'fuel_types':['AI-92','Diesel'],'is_24h':True}
    })
    Price.objects.get_or_create(place=p1, key='AI-92', price=1.20)
    Price.objects.get_or_create(place=p1, key='Diesel', price=0.95)
    p2, _ = Place.objects.get_or_create(category=rest, name='Good Eats', region='Tashkent', district='Yunusabad', defaults={
        'address':'Coffee street 5','latitude':41.3,'longitude':69.22,'details':{'meal_types':['Cafe','Fast Food'],'price_range':'medium'}
    })
    Price.objects.get_or_create(place=p2, key='Lunch', price=3.50)

class Command(BaseCommand):
    help='Load sample categories and places'
    def handle(self,*args,**options):
        handle_create()
        self.stdout.write(self.style.SUCCESS('Sample data created'))
