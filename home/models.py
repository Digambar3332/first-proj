# from django.db import models

# Create your models here.
# class contact (models.Model):
#     name=models.CharField(max_length=122)
# email=models.CharField(max_length=122)
# phone=models.CharField(max_length=12)
# desc=models.TextField()
# date=models.DateField()
from django.db import models

class Contact(models.Model):
    name = models.CharField(max_length=100)
    email = models.EmailField(max_length=25)
    phone = models.CharField(max_length=15)
    desc = models.TextField(null=True, blank=True)
    date = models.DateField()

    def __str__(self):

        return self.name

