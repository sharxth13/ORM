from django.db import models
from django.contrib import admin

class Food(models.Model):
    food_id = models.AutoField(primary_key=True)
    name = models.CharField(max_length=100)
    restaurant = models.CharField(max_length=100)
    category = models.CharField(max_length=50)
    price = models.IntegerField()
    quantity = models.IntegerField()


class FoodAdmin(admin.ModelAdmin):
    list_display = ('food_id', 'name', 'restaurant', 'category', 'price', 'quantity')
