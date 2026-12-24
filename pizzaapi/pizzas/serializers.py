from rest_framework import serializers
from .models import Pizza, Ingredient


class IngredientSerializer(serializers.ModelSerializer):
    
    class Meta:
        model = Ingredient
        fields = ["id", "name", "price", "calories"]


class PizzaSerializer(serializers.ModelSerializer):

    ingredients = serializers.ListField(
        child=serializers.CharField(),
        required=False
    )

    class Meta:
        model = Pizza
        fields = ["id", "name", "ingredients", "image_url"]
