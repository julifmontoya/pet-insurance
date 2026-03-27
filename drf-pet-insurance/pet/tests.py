from django.test import TestCase
from django.utils.timezone import now, localtime
from dateutil.relativedelta import relativedelta
from user.models import User
from pet.models import Pet


class PetModelTest(TestCase):

    def setUp(self):
        self.user = User.objects.create_user(
            email="test@test.com",
            password="123456"
        )

    def test_auto_set_coverage_dates(self):
        pet = Pet.objects.create(
            owner=self.user,
            name="Orus",
            species="DOG",
            birth_date="2020-01-01",
        )

        today = localtime(now()).date()
        print("[DEBUG] name:", pet.name)
        print("[DEBUG] species:", pet.species)
        print("[DEBUG] coverage_start:", pet.coverage_start)
        print("[DEBUG] coverage_end:", pet.coverage_end)

        self.assertEqual(pet.coverage_start, today)
        self.assertEqual(
            pet.coverage_end,
            today + relativedelta(years=1)
        )

