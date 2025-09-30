from rest_framework import viewsets
from .models import Food
from .serializers import FoodSerializer

class FoodViewSet(viewsets.ModelViewSet):
    queryset = Food.objects.all()
    serializer_class = FoodSerializer
    filterset_fields = ['category', 'calories', 'protein', 'carbs', 'fat', 'vitamins']
    search_fields = ['name', 'category', 'recommended_pairings', 'suitable_or']
