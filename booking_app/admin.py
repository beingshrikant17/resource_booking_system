from django.contrib import admin
from .models import Resource, Booking

#  Register the Resource model to make it manageable via Django Admin
admin.site.register(Resource)

#  Register the Booking model to make it visible and editable in the admin panel
admin.site.register(Booking)
