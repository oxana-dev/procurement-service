"""User-related models: custom user, email confirmation token, contacts."""

from django.contrib.auth.base_user import BaseUserManager
from django.contrib.auth.models import AbstractUser
from django.contrib.auth.validators import UnicodeUsernameValidator
from django.db import models
from django.utils.translation import gettext_lazy as _
from django.utils.crypto import get_random_string

STATE_CHOICES = (
    ('basket', 'Basket'),
    ('new', 'New'),
    ('confirmed', 'Confirmed'),
    ('assembled', 'Assembled'),
    ('sent', 'Sent'),
    ('delivered', 'Delivered'),
    ('canceled', 'Canceled'),
)

USER_TYPE_CHOICES = (
    ('shop', 'Shop'),
    ('buyer', 'Buyer'),
)


class UserManager(BaseUserManager):
    """Custom manager for the User model using email as the identifier."""

    use_in_migrations = True

    def _create_user(self, email, password, **extra_fields):
        """Create and save a user with the given email and password."""
        if not email:
            raise ValueError('The given email must be set')
        email = self.normalize_email(email)
        user = self.model(email=email, **extra_fields)
        user.set_password(password)
        user.save(using=self._db)
        return user

    def create_user(self, email, password=None, **extra_fields):
        """Create a regular user (not staff, not superuser)."""
        extra_fields.setdefault('is_staff', False)
        extra_fields.setdefault('is_superuser', False)
        return self._create_user(email, password, **extra_fields)

    def create_superuser(self, email, password, **extra_fields):
        """Create a superuser with staff and superuser flags set."""
        extra_fields.setdefault('is_staff', True)
        extra_fields.setdefault('is_superuser', True)

        if extra_fields.get('is_staff') is not True:
            raise ValueError('Superuser must have is_staff=True.')
        if extra_fields.get('is_superuser') is not True:
            raise ValueError('Superuser must have is_superuser=True.')

        return self._create_user(email, password, **extra_fields)


class User(AbstractUser):
    """Custom user model with email as the unique identifier."""

    REQUIRED_FIELDS = []
    objects = UserManager()
    USERNAME_FIELD = 'email'
    email = models.EmailField(_('email address'), unique=True)
    company = models.CharField(verbose_name='Company', max_length=40, blank=True)
    position = models.CharField(verbose_name='Position', max_length=40, blank=True)
    username_validator = UnicodeUsernameValidator()
    username = models.CharField(
        _('username'),
        max_length=150,
        help_text=_('Required. 150 characters or fewer. Letters, digits and @/./+/-/_ only.'),
        validators=[username_validator],
        error_messages={
            'unique': _('A user with that username already exists.'),
        },
    )
    is_active = models.BooleanField(
        _('active'),
        default=False,
        help_text=_(
            'Designates whether this user should be treated as active. '
            'Unselect this instead of deleting accounts.'
        ),
    )
    type = models.CharField(
        verbose_name='User type',
        choices=USER_TYPE_CHOICES,
        max_length=5,
        default='buyer',
    )

    class Meta:
        verbose_name = 'User'
        verbose_name_plural = 'Users'
        ordering = ('email',)

    def __str__(self):
        """Return the user's full name for display."""
        return f'{self.first_name} {self.last_name}'


class Contact(models.Model):
    """Delivery address and phone number associated with a user."""

    user = models.ForeignKey(
        User,
        verbose_name='User',
        related_name='contacts',
        blank=True,
        on_delete=models.CASCADE,
    )
    city = models.CharField(max_length=50, verbose_name='City')
    street = models.CharField(max_length=100, verbose_name='Street')
    house = models.CharField(max_length=15, verbose_name='House', blank=True)
    structure = models.CharField(max_length=15, verbose_name='Structure', blank=True)
    building = models.CharField(max_length=15, verbose_name='Building', blank=True)
    apartment = models.CharField(max_length=15, verbose_name='Apartment', blank=True)
    phone = models.CharField(max_length=20, verbose_name='Phone')

    class Meta:
        verbose_name = 'Contact'
        verbose_name_plural = 'Contacts'

    def __str__(self):
        """Return a human-readable address string."""
        return f'{self.city} {self.street} {self.house}'


class ConfirmEmailToken(models.Model):
    """Token used to confirm a user's email address."""

    class Meta:
        verbose_name = 'Email confirmation token'
        verbose_name_plural = 'Email confirmation tokens'

    @staticmethod
    def generate_key():
        """Generate a pseudo-random token key."""
        return get_random_string(64)

    user = models.ForeignKey(
        User,
        related_name='confirm_email_tokens',
        on_delete=models.CASCADE,
        verbose_name=_('The User which is associated to this confirmation token'),
    )
    created_at = models.DateTimeField(
        auto_now_add=True,
        verbose_name=_('When was this token generated'),
    )
    key = models.CharField(
        _('Key'),
        max_length=64,
        db_index=True,
        unique=True,
    )

    def save(self, *args, **kwargs):
        """Generate a key automatically if it is not set."""
        if not self.key:
            self.key = self.generate_key()
        return super().save(*args, **kwargs)

    def __str__(self):
        """Return a string representation of the token."""
        return f'Email confirmation token for user {self.user}'