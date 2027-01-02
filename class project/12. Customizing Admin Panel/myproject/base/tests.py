from django.test import TestCase
from .models import Devices

class DevicesTests(TestCase):
    def test_string_representation(self):
        self.assertEqual(str(Devices(name='Laptop', price=50000)), 'Laptop')
