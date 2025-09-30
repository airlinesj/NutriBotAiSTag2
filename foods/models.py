from django.db import models

# Create your models here.

class Food(models.Model):
    name = models.CharField(max_length=100, unique=True) #e.g sadza
    category = models.CharField(max_length=50) #staple, protein, vegs
    calories = models.FloatField()
    protein = models.FloatField()
    carbs = models.FloatField()
    fat = models.FloatField()
    vitamins = models.FloatField()#store vitamis info

    recommended_pairings = models.TextField(blank=True)#eg  serve with beans and vegetables
    suitable_or = models.TextField(blank=True) #eg weight-loss, balanceds

    def __str__(self):
        return self.name
