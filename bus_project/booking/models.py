from django.db import models


class Booking(models.Model):

    # Customer Information
    name = models.CharField(max_length=100)

    email = models.EmailField()

    phone = models.CharField(max_length=15)

    # Bus Information
    bus = models.CharField(max_length=100)

    # Travel Date
    travel_date = models.DateField()

    # Number of Seats
    seats = models.PositiveIntegerField()

    # Total Ticket Price
    price = models.PositiveIntegerField(default=0)

    def __str__(self):
        return self.name