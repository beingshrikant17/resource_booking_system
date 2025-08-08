from rest_framework import generics, permissions, status, serializers
from rest_framework.response import Response
from .models import Resource, Booking
from .serializers import ResourceSerializer, BookingSerializer

#  View to list all available resources
class ResourceListView(generics.ListAPIView):
    queryset = Resource.objects.all()  # Fetch all resource objects
    serializer_class = ResourceSerializer  # Use ResourceSerializer to format the response
    permission_classes = [permissions.IsAuthenticated]  # Allow only authenticated users


#  View to list current user's bookings AND allow them to create new bookings
class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer  # Use BookingSerializer for input and output
    permission_classes = [permissions.IsAuthenticated]  # Only logged-in users can access

    # Returns only the bookings that belong to the currently authenticated user
    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    # Handle booking creation logic and resource quantity check
    def perform_create(self, serializer):
        try:
            # Get the validated resource and quantity data from serializer
            resource = serializer.validated_data['resource']
            quantity = serializer.validated_data['quantity']

            # Check if requested quantity is available
            if resource.available_quantity < quantity:
                raise serializers.ValidationError("Not enough resource available.")

            # Deduct the booked quantity from the available resource stock
            resource.available_quantity -= quantity
            resource.save()

            # Save the booking, associating it with the logged-in user
            serializer.save(user=self.request.user)

        except KeyError:
            # Handles case where resource or quantity is missing in request
            raise serializers.ValidationError("Resource or quantity field is missing.")

        except Resource.DoesNotExist:
            # Handles case where resource ID does not exist in DB
            raise serializers.ValidationError("Requested resource does not exist.")
