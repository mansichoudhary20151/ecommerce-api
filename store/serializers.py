from decimal import Decimal
from django.db import transaction
from rest_framework import serializers
from .models import Order, OrderItem, Product


class ProductSerializer(serializers.ModelSerializer):
    class Meta:
        model = Product
        fields = ["id", "name", "description", "category", "price", "stock", "created_at"]
        read_only_fields = ["id", "created_at"]


class OrderItemInputSerializer(serializers.Serializer):
    product_id = serializers.IntegerField()
    quantity = serializers.IntegerField(min_value=1)


class OrderItemSerializer(serializers.ModelSerializer):
    product = ProductSerializer(read_only=True)

    class Meta:
        model = OrderItem
        fields = ["product", "quantity", "unit_price", "line_total"]


class OrderSerializer(serializers.ModelSerializer):
    items = OrderItemSerializer(many=True, read_only=True)

    class Meta:
        model = Order
        fields = ["id", "customer_name", "customer_email", "total_amount", "created_at", "items"]
        read_only_fields = ["id", "total_amount", "created_at", "items"]


class OrderCreateSerializer(serializers.ModelSerializer):
    items = OrderItemInputSerializer(many=True)

    class Meta:
        model = Order
        fields = ["customer_name", "customer_email", "items"]

    def validate_items(self, value):
        if not value:
            raise serializers.ValidationError("Order must include at least one item.")
        product_ids = [item["product_id"] for item in value]
        products = Product.objects.filter(id__in=product_ids)
        if products.count() != len(set(product_ids)):
            raise serializers.ValidationError("One or more products do not exist.")
        return value

    def create(self, validated_data):
        items_data = validated_data.pop("items")
        with transaction.atomic():
            order = Order.objects.create(total_amount=Decimal("0.00"), **validated_data)
            total_amount = Decimal("0.00")
            products = {product.id: product for product in Product.objects.select_for_update().filter(id__in=[item["product_id"] for item in items_data])}
            for item in items_data:
                product = products[item["product_id"]]
                quantity = item["quantity"]
                if quantity > product.stock:
                    raise serializers.ValidationError(
                        f"Insufficient stock for product '{product.name}'. Available: {product.stock}, requested: {quantity}."
                    )
                line_total = product.price * quantity
                OrderItem.objects.create(
                    order=order,
                    product=product,
                    quantity=quantity,
                    unit_price=product.price,
                    line_total=line_total,
                )
                product.stock -= quantity
                product.save(update_fields=["stock"])
                total_amount += line_total
            order.total_amount = total_amount
            order.save(update_fields=["total_amount"])
        return order
