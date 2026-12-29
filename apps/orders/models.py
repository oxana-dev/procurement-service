"""Order-related models: orders and order items."""

from django.db import models

from apps.products.models import ProductInfo
from apps.users.models import STATE_CHOICES, Contact, User


class Order(models.Model):
    """A user order containing multiple order items."""

    user = models.ForeignKey(
        User,
        verbose_name='User',
        related_name='orders',
        blank=True,
        on_delete=models.CASCADE,
    )
    dt = models.DateTimeField(auto_now_add=True)
    state = models.CharField(
        verbose_name='State',
        choices=STATE_CHOICES,
        max_length=15,
    )
    contact = models.ForeignKey(
        Contact,
        verbose_name='Contact',
        blank=True,
        null=True,
        on_delete=models.CASCADE,
    )

    class Meta:
        verbose_name = 'Order'
        verbose_name_plural = 'Orders'
        ordering = ('-dt',)

    def __str__(self):
        """Return the order creation date as a string."""
        return str(self.dt)


class OrderItem(models.Model):
    """A single product item within an order."""

    order = models.ForeignKey(
        Order,
        verbose_name='Order',
        related_name='ordered_items',
        blank=True,
        on_delete=models.CASCADE,
    )
    product_info = models.ForeignKey(
        ProductInfo,
        verbose_name='Product info',
        related_name='ordered_items',
        blank=True,
        on_delete=models.CASCADE,
    )
    quantity = models.PositiveIntegerField(verbose_name='Quantity')

    class Meta:
        verbose_name = 'Order item'
        verbose_name_plural = 'Order items'
        constraints = [
            models.UniqueConstraint(
                fields=['order_id', 'product_info'],
                name='unique_order_item',
            ),
        ]

    def __str__(self):
        """Return the order item description."""
        return f'{self.product_info} x {self.quantity}'