from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient
from rest_framework.authtoken.models import Token
from .models import Resource

# Test class for all booking-related API tests
class BookingTests(APITestCase):

    def setUp(self):
        # Create a test user and authenticate using token
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)

        # Create a test resource with limited quantity
        self.resource = Resource.objects.create(
            name="Test Resource",
            description="Test Description",
            total_quantity=10,
            available_quantity=10
        )

    # Test: List available resources
    def test_list_resources(self):
        response = self.client.get("/api/getAllResources/")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)  # At least one resource should be returned

    # Test: Book a valid quantity of a valid resource
    def test_valid_booking(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 2
        }, format='json')
        self.assertEqual(response.status_code, 201)  # Booking created successfully

    # Test: Try to book more than available quantity
    def test_booking_exceeding_quantity(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 99  # Exceeds available quantity
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Not enough resource available.", str(response.data))

    # Test: Try booking with zero quantity
    def test_booking_zero_quantity(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 0  # Invalid quantity
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Ensure this value is greater than or equal to 1", str(response.data))

    # Test: Try booking with a negative quantity
    def test_booking_negative_quantity(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": -5  # Invalid quantity
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Ensure this value is greater than or equal to 1", str(response.data))

    # Test: Try booking a resource that doesn't exist
    def test_booking_invalid_resource(self):
        response = self.client.post("/api/bookResource/", {
            "resource": 9999,  # Non-existent resource ID
            "quantity": 1
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Requested resource ID does not exist.", str(response.data))

    # Test: Try booking without authentication (no token)
    def test_booking_without_authentication(self):
        self.client.credentials()  # Remove token from client
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 1
        }, format='json')
        self.assertEqual(response.status_code, 401)  # Unauthorized
