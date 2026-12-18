from rest_framework import serializers
from .models import Book, Category, Order

class CategorySerializer(serializers.ModelSerializer):
    class Meta:
        model = Category
        fields = ["id", "name", "slug"]

class BookSerializer(serializers.ModelSerializer):
    category_name = serializers.CharField(source="category.name", read_only=True)
    class Meta:
        model = Book
        fields = ["id", "title", "author", "description", "price", "cover",
                  "stock", "featured", "category", "category_name"]

class OrderSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["id", "customer_name", "phone", "address", "note",
                  "total", "status", "created_at"]
