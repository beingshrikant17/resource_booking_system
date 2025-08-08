from rest_framework import serializers
from .models import Resource, Booking

class ResourceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Resource
        fields = '__all__'

class BookingSerializer(serializers.ModelSerializer):
    resource = serializers.PrimaryKeyRelatedField(
        queryset=Resource.objects.all(),
        error_messages={
            'does_not_exist': 'Requested resource ID does not exist.',
            'incorrect_type': 'Resource ID must be an integer.'
        }
    )

    class Meta:
        model = Booking
        fields = ['id', 'resource', 'quantity']
