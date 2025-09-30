from django.contrib import admin
from .models import Food

admin.site.register(Food)

@admin.register(Food)
class FoodAdmin(admin.ModelAdmin)
    list_display = ('name', 'category', 'calories','protein', 'carbs', 'fat' , 'suitable_for')
    search_fields = ('name', 'category')
    
