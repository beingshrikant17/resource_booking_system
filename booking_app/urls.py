from django.urls import path
from .views import ResourceListView, BookingListCreateView

# URL configuration for the booking_app
urlpatterns = [
    # Endpoint to list all available resources
    path('getAllResources/', ResourceListView.as_view(), name='get_all_resources'),

    # Endpoint to book a resource (POST) or view bookings (GET)
    # Since BookingListCreateView handles both listing and creating bookings,
    # it is reused for both booking and retrieving user's bookings
    path('bookResource/', BookingListCreateView.as_view(), name='book_resource'),

    # Endpoint to get all bookings made by the logged-in user
    path('getBookings/', BookingListCreateView.as_view(), name='get_bookings'),
]
