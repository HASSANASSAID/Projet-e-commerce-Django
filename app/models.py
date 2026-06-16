from django.db import models
from django.contrib.auth.models import User 

# Create your models here
STATE_CHOICES = (
    ('Casablanca-Settat', 'Casablanca-Settat'),
    ('Rabat-Salé-Kénitra', 'Rabat-Salé-Kénitra'),
    ('Marrakech-Safi', 'Marrakech-Safi'),
    ('Fès-Meknès', 'Fès-Meknès'),
    ('Tanger-Tétouan-Al Hoceïma', 'Tanger-Tétouan-Al Hoceïma'),
    ('Oriental', 'Oriental'),
    ('Béni Mellal-Khénifra', 'Béni Mellal-Khénifra'),
    ('Drâa-Tafilalet', 'Drâa-Tafilalet'),
    ('Souss-Massa', 'Souss-Massa'),
    ('Guelmim-Oued Noun', 'Guelmim-Oued Noun'),
    ('Laâyoune-Sakia El Hamra', 'Laâyoune-Sakia El Hamra'),
    ('Dakhla-Oued Ed-Dahab', 'Dakhla-Oued Ed-Dahab'),
)
CATEGORY_CHOICES = (
    ('CR', 'CRUD'),
    ('ML', 'MILK'),
    ('LS', 'Lessi'),
    ('MS', 'Melkshake'),
    ('PN', 'panner'),
    ('GH', 'Ghee'),
    ('CZ', 'cheese'),    # ← uppercase
    ('IC', 'Ice Cream'), # ← uppercase
)

class Product(models.Model):
    title = models.CharField(max_length=100)
    selling_price = models.FloatField()
    discounted_price = models.FloatField()
    description = models.TextField()
    composition = models.TextField(default="")
    product_image = models.ImageField(upload_to='product')
    category = models.CharField(choices=CATEGORY_CHOICES, max_length=2)
    prodapp = models.TextField(blank=True, null=True)

    def __str__(self):
        return self.title

class Customer(models.Model):
    user = models.ForeignKey('auth.User', on_delete=models.CASCADE)
    name = models.CharField(max_length=200)
    locality = models.CharField(max_length=200)
    city = models.CharField(max_length=50)
    mobile = models.CharField(max_length=20)
    zipcode = models.IntegerField()
    state = models.CharField(choices=STATE_CHOICES,max_length=50)
    def __str__(self):
        return self.name

    