# from django.db import models

# Create your models here.

from django.db import models
import datetime
from django.utils import timezone


class Group(models.Model):
    group_name = models.CharField(max_length=100)
    group_description = models.CharField(max_length=200)
    group_logo_header = models.ImageField()
    group_logo_footer = models.ImageField()
    group_date_creation = models.DateTimeField('date published')
    group_date_update = models.DateTimeField('date published')


    # ...

    def __str__(self):
        return self.group_name
        # ...
    def __str__(self):
        return self.group_description 
        # ...
    def __str__(self):
        return self.group_logo_header 
        # ...
    def __str__(self):
        return self.group_logo_footer 
    # ...
    def __str__(self):
        return self.group_date_creation
        # ...
    def __str__(self):
        return self.group_date_update

    def getData():
        # data_group = Group.objects.get_queryset('SELECT * FROM public.pipo_group')
        data_group = Group.objects.all()
        # data_group = Group.objects.raw('''INSERT INTO public.pipo_group(
        #                                group_name, group_description, group_logo_header, group_logo_footer, group_date_creation) 
        #                                VALUES ( 'data_foot', 'data management enterprise', 'pipo/assets/Logo.png', 'pipo/assets/Logo.png', CURRENT_TIMESTAMP );''')
        print(True)
        # print(data_group)
        return data_group.__dict__
    
    def __str__(self):
        return self.getData()


class Reference(models.Model):
    reference_name = models.CharField(max_length=100)
    reference_description = models.CharField(max_length=200)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    reference_date_creation = models.DateTimeField('date published')
    reference_date_update = models.DateTimeField('date published')

    # ...
    def __str__(self):
        return self.reference_name
        # ...
    def __str__(self):
        return self.reference_description
        # ...
    def __str__(self):
        return self.group
        # ...
    def __str__(self):
        return self.reference_date_creation
        # ...
    def __str__(self):
        return self.reference_date_update
        # ...


class Concept(models.Model):
    concept_name = models.CharField(max_length=100)
    concept_description = models.CharField(max_length=200)
    concept_logo = models.ImageField()
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    concept_date_creation = models.DateTimeField('date published')
    concept_date_update = models.DateTimeField('date published')

    # ...
    def __str__(self):
        return self.concept_name
        # ...
    def __str__(self):
        return self.concept_description
        # ...
    def __str__(self):
        return self.concept_logo
        # ...
    def __str__(self):
        return self.group
        # ...
    def __str__(self):
        return self.concept_date_creation
        # ...
    def __str__(self):
        return self.concept_date_update
        # ...




class Processus(models.Model):
    processus_name = models.CharField(max_length=100)
    processus_description = models.CharField(max_length=200)
    processus_date_creation = models.DateTimeField('date published')
    processus_date_update = models.DateTimeField('date published')

    # ...
    def __str__(self):
        return self.processus_name
        # ...
    def __str__(self):
        return self.processus_description
        # ...
    def __str__(self):
        return self.processus_date_creation
        # ...
    def __str__(self):
        return self.processus_date_update
        # ...


class Activite(models.Model):
    activite_name = models.CharField(max_length=100)
    activite_description = models.CharField(max_length=200)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    processus = models.ForeignKey(Processus, on_delete=models.CASCADE)
    activite_date_creation = models.DateTimeField('date published')
    activite_date_update = models.DateTimeField('date published')

    # ...
    def __str__(self):
        return self.activite_name
        # ...
    def __str__(self):
        return self.activite_description
        # ...
    def __str__(self):
        return self.processus
        # ...
    def __str__(self):
        return self.group
        # ...
    def __str__(self):
        return self.activite_date_creation
        # ...
    def __str__(self):
        return self.activite_date_update
        # ...

class Mision(models.Model):
    mision_name = models.CharField(max_length=100)
    mision_description = models.CharField(max_length=200)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    mision_date_creation = models.DateTimeField('date published')
    mision_date_update = models.DateTimeField('date published')

    # ...
    def __str__(self):
        return self.mision_name
        # ...
    def __str__(self):
        return self.mision_description
        # ...
    def __str__(self):
        return self.group
        # ...
    def __str__(self):
        return self.mision_date_creation
        # ...
    def __str__(self):
        return self.mision_date_update
        # ...

class Contact(models.Model):
    contact_type = models.CharField(max_length=100)
    contact_number = models.IntegerField()
    contact_description = models.CharField(max_length=200)
    group = models.ForeignKey(Group, on_delete=models.CASCADE)
    contact_date_creation = models.DateTimeField('date published')
    contact_date_update = models.DateTimeField('date published')

    # ...
    def __str__(self):
        return self.contact_type
        # ...
    def __str__(self):
        return self.contact_number
        # ...
    def __str__(self):
        return self.contact_description
        # ...
    def __str__(self):
        return self.group
        # ...
    def __str__(self):
        return self.contact_date_creation
        # ...
    # def __str__(self):
    #     return self.contact_date_update
    #     # ...



