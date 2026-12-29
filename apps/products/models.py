"""Product catalog models: shops, categories, products, parameters."""

from django.db import models

from apps.users.models import User


class Shop(models.Model):
    """A supplier shop that offers products."""

    name = models.CharField(max_length=50, verbose_name='Name')
    url = models.URLField(verbose_name='URL', null=True, blank=True)
    user = models.OneToOneField(
        User,
        verbose_name='User',
        blank=True,
        null=True,
        on_delete=models.CASCADE,
    )
    state = models.BooleanField(verbose_name='Order acceptance status', default=True)

    class Meta:
        verbose_name = 'Shop'
        verbose_name_plural = 'Shops'
        ordering = ('-name',)

    def __str__(self):
        """Return the shop name."""
        return self.name


class Category(models.Model):
    """A product category that can be associated with multiple shops."""

    name = models.CharField(max_length=40, verbose_name='Name')
    shops = models.ManyToManyField(
        Shop,
        verbose_name='Shops',
        related_name='categories',
        blank=True,
    )

    class Meta:
        verbose_name = 'Category'
        verbose_name_plural = 'Categories'
        ordering = ('-name',)

    def __str__(self):
        """Return the category name."""
        return self.name


class Product(models.Model):
    """A generic product that belongs to a category."""

    name = models.CharField(max_length=80, verbose_name='Name')
    category = models.ForeignKey(
        Category,
        verbose_name='Category',
        related_name='products',
        blank=True,
        on_delete=models.CASCADE,
    )

    class Meta:
        verbose_name = 'Product'
        verbose_name_plural = 'Products'
        ordering = ('-name',)

    def __str__(self):
        """Return the product name."""
        return self.name


class ProductInfo(models.Model):
    """Shop-specific product details: price, quantity, external ID."""

    model = models.CharField(max_length=80, verbose_name='Model', blank=True)
    external_id = models.PositiveIntegerField(verbose_name='External ID')
    product = models.ForeignKey(
        Product,
        verbose_name='Product',
        related_name='product_infos',
        blank=True,
        on_delete=models.CASCADE,
    )
    shop = models.ForeignKey(
        Shop,
        verbose_name='Shop',
        related_name='product_infos',
        blank=True,
        on_delete=models.CASCADE,
    )
    quantity = models.PositiveIntegerField(verbose_name='Quantity')
    price = models.PositiveIntegerField(verbose_name='Price')
    price_rrc = models.PositiveIntegerField(verbose_name='Recommended retail price')

    class Meta:
        verbose_name = 'Product info'
        verbose_name_plural = 'Product info'
        constraints = [
            models.UniqueConstraint(
                fields=['product', 'shop', 'external_id'],
                name='unique_product_info',
            ),
        ]

    def __str__(self):
        """Return the product name and shop name."""
        return f'{self.product} ({self.shop})'


class Parameter(models.Model):
    """A product parameter name (e.g. color, size)."""

    name = models.CharField(max_length=40, verbose_name='Name')

    class Meta:
        verbose_name = 'Parameter'
        verbose_name_plural = 'Parameters'
        ordering = ('-name',)

    def __str__(self):
        """Return the parameter name."""
        return self.name


class ProductParameter(models.Model):
    """A value of a parameter for a specific product info entry."""

    product_info = models.ForeignKey(
        ProductInfo,
        verbose_name='Product info',
        related_name='product_parameters',
        blank=True,
        on_delete=models.CASCADE,
    )
    parameter = models.ForeignKey(
        Parameter,
        verbose_name='Parameter',
        related_name='product_parameters',
        blank=True,
        on_delete=models.CASCADE,
    )
    value = models.CharField(verbose_name='Value', max_length=100)

    class Meta:
        verbose_name = 'Product parameter'
        verbose_name_plural = 'Product parameters'
        constraints = [
            models.UniqueConstraint(
                fields=['product_info', 'parameter'],
                name='unique_product_parameter',
            ),
        ]

    def __str__(self):
        """Return the parameter name and value."""
        return f'{self.parameter}: {self.value}'