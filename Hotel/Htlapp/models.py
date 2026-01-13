from django.db import models

# Create your models here.
class Logins_Form(models.Model):
    name=models.CharField(max_length=20)
    email=models.EmailField()
    phone = models.CharField(max_length=10)
    password = models.CharField(max_length=128) 
    
# models.py
from django.db import models

class Room(models.Model):
    ROOM_TYPES = [
        ("Deluxe", "Deluxe"),
        ("Executive", "Executive"),
        ("Family", "Family")
    ]

    room_type = models.CharField(max_length=20, choices=ROOM_TYPES)
    room_number = models.CharField(max_length=10)
    beds = models.IntegerField()
    price_per_night = models.IntegerField()
    image = models.URLField()
    is_available = models.BooleanField(default=True)

    def __str__(self):
        return f"{self.room_number} - {self.room_type}"
