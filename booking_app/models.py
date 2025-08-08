from django.db import models
from django.contrib.auth.models import User
from django.core.validators import MinValueValidator

# Represents a resource that users can book (e.g., rooms, items, etc.)
class Resource(models.Model):
    name = models.CharField(max_length=100)  # Name of the resource
    description = models.TextField(blank=True)  # Optional description
    total_quantity = models.PositiveIntegerField()  # Total available stock
    available_quantity = models.PositiveIntegerField()  # Currently available stock

    def __str__(self):
        return self.name  # Used to display resource names in admin or shell

# Represents a booking made by a user for a resource
class Booking(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)  # The user who made the booking
    resource = models.ForeignKey(Resource, on_delete=models.CASCADE)  # The resource being booked
    quantity = models.IntegerField(validators=[MinValueValidator(1)])  # Number of units booked (must be ≥1)
    booking_time = models.DateTimeField(auto_now_add=True)  # Timestamp when the booking was made

    def __str__(self):
        return f"{self.user.username} booked {self.quantity} of {self.resource.name}"  # Human-readable description
