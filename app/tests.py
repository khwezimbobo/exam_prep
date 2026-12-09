from rest_framework.test import APITestCase
from .models import User, Organization
# Create your tests here.
class BerthAPITests(APITestCase):
    def setUp(self):
        self.organization = Organization.objects.create(name="test org")

        self.user = User.objects.create_user(
            username="bebe",
            password="12345678",
            organizaton=self.organization
        )

    def test_created_berth_record_has_users_org(self):
        self.client.force_authenticate(user=self.user)

        response = self.client.post(
            '/api/berth-allocations/',
            data={
                "manifest_ref": "PORT-CPT-4096",
                "vessel_name": "MV Table Bay",
                "terminal_berth": "Berth-602-Container",
                "booking_status": "SCHEDULED",
                "cargo_tonnade": "18450.50",
                "berth_utilization_pct": "78.25"
            }
        )

        self.assertEqual(
            response.data['organization'],
            self.organization.id
        )
