from django.contrib import admin
from .models import Category, Place, Rating, Price
@admin.register(Category)
class CategoryAdmin(admin.ModelAdmin):
    list_display = ('name','slug')
    prepopulated_fields = {'slug':('name',)}
    search_fields = ('name',)
@admin.register(Place)
class PlaceAdmin(admin.ModelAdmin):
    list_display = ('name','category','region','district','created_at')
    search_fields = ('name','region','district','address')
    list_filter = ('category',)
    readonly_fields = ('created_at',)
@admin.register(Rating)
class RatingAdmin(admin.ModelAdmin):
    list_display = ('place','user','score','created_at')
@admin.register(Price)
class PriceAdmin(admin.ModelAdmin):
    list_display = ('place','key','price','updated_at')
