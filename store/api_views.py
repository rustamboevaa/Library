from rest_framework import viewsets
from .models import Book, Category, Order
from .serializers import BookSerializer, CategorySerializer, OrderSerializer

class BookViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Book.objects.select_related("category").all()
    serializer_class = BookSerializer
    search_fields = ["title", "author", "description"]
    filterset_fields = ["category", "featured"]

class CategoryViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Category.objects.all()
    serializer_class = CategorySerializer

class OrderViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = Order.objects.all()
    serializer_class = OrderSerializer
