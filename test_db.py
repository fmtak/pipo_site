import django
import os
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'pipo_site.settings')
# django.setup()
from django.test import TestCase

from pipo import models


# Create your tests here.

data = models.Group.getData()
print(data)
# for g in data:
#     print(g)

