from django.db import models


class Ingredient(models.Model):
    name = models.CharField(max_length=50, unique=True)
    price = models.DecimalField(max_digits=5, decimal_places=2)
    calories = models.IntegerField()


    def __str__(self):
        return self.name



class Pizza(models.Model):
    name = models.CharField(max_length=100, unique=True)
    ingredients = models.JSONField(default=list)
    # ingredients = models.ManyToManyField(Ingredient)
    image_url = models.URLField(blank=True)

    
    def __str__(self):
        return self.name
