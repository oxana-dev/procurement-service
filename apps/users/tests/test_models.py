"""Tests for user-related models."""

from django.test import TestCase

from apps.users.models import ConfirmEmailToken, Contact, User


class UserModelTest(TestCase):
    """Test cases for the custom User model."""

    def test_create_user(self):
        """Test that a regular user can be created with email and password."""
        user = User.objects.create_user(
            email='buyer@example.com',
            password='testpassword123',
            username='buyer1',
        )
        self.assertEqual(user.email, 'buyer@example.com')
        self.assertTrue(user.check_password('testpassword123'))
        self.assertFalse(user.is_staff)
        self.assertFalse(user.is_superuser)
        self.assertEqual(user.type, 'buyer')

    def test_create_superuser(self):
        """Test that a superuser can be created with proper flags."""
        user = User.objects.create_superuser(
            email='admin@example.com',
            password='adminpassword123',
            username='admin1',
        )
        self.assertTrue(user.is_staff)
        self.assertTrue(user.is_superuser)

    def test_user_str(self):
        """Test that the string representation returns the full name."""
        user = User.objects.create_user(
            email='buyer@example.com',
            password='testpassword123',
            username='buyer1',
            first_name='John',
            last_name='Doe',
        )
        self.assertEqual(str(user), 'John Doe')

    def test_contact_str(self):
        """Test that the contact string representation returns the address."""
        user = User.objects.create_user(
            email='buyer@example.com',
            password='testpassword123',
            username='buyer1',
        )
        contact = Contact.objects.create(
            user=user,
            city='Moscow',
            street='Tverskaya',
            house='1',
            phone='+79991234567',
        )
        self.assertEqual(str(contact), 'Moscow Tverskaya 1')

    def test_confirm_email_token_generates_key(self):
        """Test that a token key is generated automatically on save."""
        user = User.objects.create_user(
            email='buyer@example.com',
            password='testpassword123',
            username='buyer1',
        )
        token = ConfirmEmailToken.objects.create(user=user)
        self.assertIsNotNone(token.key)
        self.assertEqual(len(token.key), 64)