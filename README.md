# Ex02 Django ORM Web Application
# Date:02.12.2026
# AIM
To develop a Django application to store and retrieve data from a Swiggy/Zomato database using Object Relational Mapping(ORM).

# DESIGN STEPS
## STEP 1:
Clone the problem from GitHub

## STEP 2:
Create a new app in Django project

## STEP 3:
Enter the code for admin.py and models.py

## STEP 4:
Execute Django admin and create details for 10 Orders

# PROGRAM
```
admin.py

from django.contrib import admin
from .models import Food, FoodAdmin

admin.site.register(Food, FoodAdmin)


models.py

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

```
# OUTPUT
![alt text](<Screenshot 2026-12-02 215419.png>)

# RESULT
Thus the program for creating a database using ORM hass been executed successfully
