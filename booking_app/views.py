from rest_framework import generics, permissions, status, serializers
from rest_framework.response import Response
from .models import Resource, Booking
from .serializers import ResourceSerializer, BookingSerializer

class ResourceListView(generics.ListAPIView):
    queryset = Resource.objects.all()
    serializer_class = ResourceSerializer
    permission_classes = [permissions.IsAuthenticated]

class BookingListCreateView(generics.ListCreateAPIView):
    serializer_class = BookingSerializer
    permission_classes = [permissions.IsAuthenticated]

    def get_queryset(self):
        return Booking.objects.filter(user=self.request.user)

    def perform_create(self, serializer):
        try:
            resource = serializer.validated_data['resource']
            quantity = serializer.validated_data['quantity']

            if resource.available_quantity < quantity:
                raise serializers.ValidationError("Not enough resource available.")

            resource.available_quantity -= quantity
            resource.save()

            serializer.save(user=self.request.user)

        except KeyError:
            raise serializers.ValidationError("Resource or quantity field is missing.")

        except Resource.DoesNotExist:
            raise serializers.ValidationError("Requested resource does not exist.")
