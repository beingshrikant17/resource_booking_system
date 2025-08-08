from django.contrib.auth.models import User
from rest_framework.test import APITestCase, APIClient
from rest_framework.authtoken.models import Token
from .models import Resource

class BookingTests(APITestCase):

    def setUp(self):
        self.user = User.objects.create_user(username="testuser", password="testpass123")
        self.token = Token.objects.create(user=self.user)
        self.client = APIClient()
        self.client.credentials(HTTP_AUTHORIZATION='Token ' + self.token.key)
        self.resource = Resource.objects.create(
            name="Test Resource",
            description="Test Description",
            total_quantity=10,
            available_quantity=10
        )

    def test_list_resources(self):
        response = self.client.get("/api/getAllResources/")
        self.assertEqual(response.status_code, 200)
        self.assertGreaterEqual(len(response.data), 1)

    def test_valid_booking(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 2
        }, format='json')
        self.assertEqual(response.status_code, 201)

    def test_booking_exceeding_quantity(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 99
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Not enough resource available.", str(response.data))

    def test_booking_zero_quantity(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 0
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Ensure this value is greater than or equal to 1", str(response.data))

    def test_booking_negative_quantity(self):
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": -5
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Ensure this value is greater than or equal to 1", str(response.data))

    def test_booking_invalid_resource(self):
        response = self.client.post("/api/bookResource/", {
            "resource": 9999,
            "quantity": 1
        }, format='json')
        self.assertEqual(response.status_code, 400)
        self.assertIn("Requested resource ID does not exist.", str(response.data))


    def test_booking_without_authentication(self):
        self.client.credentials()  # remove token
        response = self.client.post("/api/bookResource/", {
            "resource": self.resource.id,
            "quantity": 1
        }, format='json')
        self.assertEqual(response.status_code, 401)
