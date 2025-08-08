from rest_framework import serializers
from .models import Resource, Booking

# Serializer to convert Resource model instances to JSON and vice versa
class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = '__all__'  # Includes all fields of the Resource model

# Serializer to handle booking creation and validation
class BookingSerializer(serializers.ModelSerializer):
    # Ensures the resource field is a valid existing Resource ID
    resource = serializers.PrimaryKeyRelatedField(
        queryset=Resource.objects.all(),
        error_messages={
            'does_not_exist': 'Requested resource ID does not exist.',
            'incorrect_type': 'Resource ID must be an integer.'
        }
    )

    class Meta:
        model = Booking
        fields = ['id', 'resource', 'quantity']  # Fields exposed through the API
