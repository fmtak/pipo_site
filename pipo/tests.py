from django.test import TestCase
from .models import Group 

# Create your tests here.

class GroupTestCase(TestCase):
    def setUp(self):
        Group.objects.all
        return super().setUp()