from django.db import models
from django.contrib.auth import get_user_model
from django.core.validators import MinValueValidator, MaxValueValidator
try:
    from django.db.models import JSONField
except:
    from django.contrib.postgres.fields import JSONField
User = get_user_model()

class Category(models.Model):
    name = models.CharField(max_length=120, unique=True)
    slug = models.SlugField(max_length=140, unique=True)
    filter_schema = JSONField(default=list, blank=True, help_text='List of filter keys for this category, e.g. ["region","district","details.fuel_types","details.is_24h","rating"]')
    def __str__(self):
        return self.name

class Place(models.Model):
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='places')
    name = models.CharField(max_length=250)
    region = models.CharField(max_length=120, blank=True)
    district = models.CharField(max_length=120, blank=True)
    address = models.CharField(max_length=400, blank=True)
    latitude = models.FloatField(null=True, blank=True)
    longitude = models.FloatField(null=True, blank=True)
    details = JSONField(default=dict, blank=True, help_text='Category-specific details stored as JSON')
    created_at = models.DateTimeField(auto_now_add=True)

    def average_rating(self):
        qs = self.ratings.all()
        if not qs.exists():
            return None
        return round(qs.aggregate(models.Avg('score'))['score__avg'], 2)

    def best_price(self, key=None):
        if key:
            p = self.prices.filter(key__iexact=key).order_by('price').first()
            return p.price if p else None
        return None

    def __str__(self):
        return f"{self.name} ({self.category.name})"

class Rating(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    place = models.ForeignKey(Place, related_name='ratings', on_delete=models.CASCADE)
    score = models.PositiveSmallIntegerField(validators=[MinValueValidator(1), MaxValueValidator(5)])
    comment = models.TextField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)
    class Meta:
        unique_together = ('user', 'place')
    def __str__(self):
        return f"{self.user} -> {self.place} ({self.score})"

class Price(models.Model):
    place = models.ForeignKey(Place, related_name='prices', on_delete=models.CASCADE)
    key = models.CharField(max_length=120)  # e.g., 'AI-92', 'Lunch'
    price = models.DecimalField(max_digits=10, decimal_places=2)
    updated_at = models.DateTimeField(auto_now=True)
    def __str__(self):
        return f"{self.place.name} - {self.key}: {self.price}"
