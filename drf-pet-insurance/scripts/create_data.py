from django.contrib.auth import get_user_model
from pet.models import Pet

User = get_user_model()

def run():
    # Create user
    user, _ = User.objects.get_or_create(
        email="test1@test.com"
    )
    user.set_password("123456")
    user.save()

    pets = []

    for i in range(5):
        pet = Pet.objects.create(
            owner=user,
            name=f"Pet-{i}",
            species="DOG",
            birth_date="2020-01-01",
        )
        pets.append(pet)

    print(f"Created {len(pets)} pets ✅")