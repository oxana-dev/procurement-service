"""Tests for product catalog models."""

from django.test import TestCase

from apps.products.models import (
    Category,
    Parameter,
    Product,
    ProductInfo,
    ProductParameter,
    Shop,
)
from apps.users.models import User


class ProductModelsTest(TestCase):
    """Test cases for shop, category, product, and parameter models."""

    def setUp(self):
        """Create shared test data for product model tests."""
        self.shop = Shop.objects.create(name='Shop 1', url='https://shop1.example.com')
        self.category = Category.objects.create(name='Electronics')
        self.category.shops.add(self.shop)
        self.product = Product.objects.create(name='Laptop', category=self.category)
        self.product_info = ProductInfo.objects.create(
            product=self.product,
            shop=self.shop,
            external_id=1,
            quantity=10,
            price=1000,
            price_rrc=1200,
        )

    def test_shop_str(self):
        """Test that the shop string representation returns its name."""
        self.assertEqual(str(self.shop), 'Shop 1')

    def test_category_str(self):
        """Test that the category string representation returns its name."""
        self.assertEqual(str(self.category), 'Electronics')

    def test_product_str(self):
        """Test that the product string representation returns its name."""
        self.assertEqual(str(self.product), 'Laptop')

    def test_product_info_str(self):
        """Test that the product info string representation includes product and shop."""
        self.assertEqual(str(self.product_info), 'Laptop (Shop 1)')

    def test_product_info_unique_constraint(self):
        """Test that duplicate product info entries for the same shop are rejected."""
        from django.db import IntegrityError

        with self.assertRaises(IntegrityError):
            ProductInfo.objects.create(
                product=self.product,
                shop=self.shop,
                external_id=1,
                quantity=5,
                price=900,
                price_rrc=1100,
            )

    def test_product_parameter_creation(self):
        """Test that a product parameter can be created and linked to product info."""
        parameter = Parameter.objects.create(name='Color')
        product_parameter = ProductParameter.objects.create(
            product_info=self.product_info,
            parameter=parameter,
            value='Black',
        )
        self.assertEqual(str(product_parameter), 'Color: Black')