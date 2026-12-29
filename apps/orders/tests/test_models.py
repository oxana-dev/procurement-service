"""Tests for order-related models."""

from django.test import TestCase

from apps.orders.models import Order, OrderItem
from apps.products.models import Category, Product, ProductInfo, Shop
from apps.users.models import User


class OrderModelsTest(TestCase):
    """Test cases for order and order item models."""

    def setUp(self):
        """Create shared test data for order model tests."""
        self.user = User.objects.create_user(
            email='buyer@example.com',
            password='testpassword123',
            username='buyer1',
        )
        self.shop = Shop.objects.create(name='Shop 1')
        self.category = Category.objects.create(name='Electronics')
        self.product = Product.objects.create(name='Laptop', category=self.category)
        self.product_info = ProductInfo.objects.create(
            product=self.product,
            shop=self.shop,
            external_id=1,
            quantity=10,
            price=1000,
            price_rrc=1200,
        )
        self.order = Order.objects.create(user=self.user, state='basket')

    def test_order_str(self):
        """Test that the order string representation is not empty."""
        self.assertTrue(str(self.order))

    def test_order_item_creation(self):
        """Test that an order item can be created and linked to an order."""
        item = OrderItem.objects.create(
            order=self.order,
            product_info=self.product_info,
            quantity=2,
        )
        self.assertEqual(item.quantity, 2)
        self.assertEqual(item.order, self.order)

    def test_order_item_unique_constraint(self):
        """Test that duplicate order items for the same product are rejected."""
        from django.db import IntegrityError

        OrderItem.objects.create(
            order=self.order,
            product_info=self.product_info,
            quantity=2,
        )
        with self.assertRaises(IntegrityError):
            OrderItem.objects.create(
                order=self.order,
                product_info=self.product_info,
                quantity=1,
            )