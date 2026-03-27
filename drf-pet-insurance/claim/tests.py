from rest_framework.test import APITestCase
from user.models import User
from pet.models import Pet
from datetime import date, timedelta


class ClaimFlowTest(APITestCase):
    def setUp(self):
        # Create user
        self.user = User.objects.create_user(
            email="test@test.com",
            password="123456"
        )

        # Login
        response = self.client.post("/v1/login/", {
            "email": "test@test.com",
            "password": "123456"
        })

        self.token = response.data["access"]
        self.client.credentials(HTTP_AUTHORIZATION=f"Bearer {self.token}")

        # Create pet
        self.pet = Pet.objects.create(
            owner=self.user,
            name="Orus",
            species="DOG",
            birth_date="2020-01-01",
        )

    def test_invalid_coverage(self):
        future_date = date.today() + timedelta(days=2000)
    
        response = self.client.post("/v1/claims/create/", {
            "pet": self.pet.id,
            "invoice_date": future_date,
            "date_of_event": future_date,
            "amount": "100.00"
        }, format="json")

        print("[DEBUG] Valid Coverage")
        print(response.data)
        self.assertEqual(response.status_code, 400)

    def test_create_claim_and_status_flow(self):
        # Create claim
        response = self.client.post("/v1/claims/create/", {
            "pet": self.pet.id,
            "invoice_date": date.today(),
            "date_of_event": date.today(),
            "amount": "100.00"
        }, format="json")

        print("[DEBUG] Claim Status")
        print(response.data)
        claim_id = response.data["id"]
        response = self.client.get(f"/v1/claims/{claim_id}/")

        print("[DEBUG] Final status:", response.data["status"])
        self.assertEqual(response.data["status"], "IN_REVIEW")
