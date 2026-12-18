from django.urls import path
from rest_framework.routers import DefaultRouter
from .api_views import BookViewSet, CategoryViewSet, OrderViewSet

router = DefaultRouter()
router.register("books", BookViewSet)
router.register("categories", CategoryViewSet)
router.register("orders", OrderViewSet)

urlpatterns = router.urls
