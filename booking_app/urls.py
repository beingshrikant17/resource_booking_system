from django.urls import path
from .views import ResourceListView, BookingListCreateView

urlpatterns = [
    path('getAllResources/', ResourceListView.as_view(), name='get_all_resources'),
    path('bookResource/', BookingListCreateView.as_view(), name='book_resource'),
    path('getBookings/', BookingListCreateView.as_view(), name='get_bookings'),
]
