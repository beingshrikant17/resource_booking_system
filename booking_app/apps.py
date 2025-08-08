from django.apps import AppConfig

# ✅ Configuration class for the booking_app Django application
class BookingAppConfig(AppConfig):
    #  Automatically use BigAutoField for model primary keys unless specified otherwise
    default_auto_field = 'django.db.models.BigAutoField'
    
    #  Name of the Django app as it appears in INSTALLED_APPS
    name = 'booking_app'
