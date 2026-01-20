from django.db import models

class Homes(models.Model):
    city = models.CharField(max_length=20)
    address = models.CharField(max_length=50)
    rooms = models.IntegerField()
    price = models.IntegerField()
    phone_number = models.IntegerField()

    def __str__(self):
        return self.city

