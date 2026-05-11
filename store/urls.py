from django.urls import path
from .views import OrderCreateAPIView, OrderListAPIView, ProductListCreateAPIView, ProductRetrieveAPIView

urlpatterns = [
    path("products/", ProductListCreateAPIView.as_view(), name="product-list-create"),
    path("products/<int:pk>/", ProductRetrieveAPIView.as_view(), name="product-detail"),
    path("orders/", OrderCreateAPIView.as_view(), name="order-create"),
    path("orders/list/", OrderListAPIView.as_view(), name="order-list"),
]
