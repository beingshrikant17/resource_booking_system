from django.contrib import admin
from django.urls import path, include
from rest_framework.authtoken.views import obtain_auth_token

# Root URL configuration
urlpatterns = [
    # Admin panel route (Django default)
    path('admin/', admin.site.urls),

    # Include URLs from the booking_app under the '/api/' prefix
    path('api/', include('booking_app.urls')),

    # Endpoint for obtaining authentication token (login)
    # Expects POST request with 'username' and 'password'
    path('api/getTokenForLogin/', obtain_auth_token),
]
