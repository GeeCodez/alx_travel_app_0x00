from django.core.management.base import BaseCommand
from listings.models import Listing
from django.contrib.auth import get_user_model
import random

User = get_user_model()


class Command(BaseCommand):
    help = "Seed the database with sample listings"

    def handle(self, *args, **options):
        self.stdout.write("Seeding listings...")

        # Example: get or create a host user
        host, created = User.objects.get_or_create(username="host1")
        if created:
            host.set_password("password123")
            host.save()

        # Create 5 sample listings
        for i in range(1, 6):
            Listing.objects.create(
                name=f"Sample Property {i}",
                description=f"This is a description for property {i}.",
                location=random.choice(["Accra", "Kumasi", "Takoradi", "Tamale"]),
                price_per_night=random.randint(50, 200),
                host=host
            )

        self.stdout.write(self.style.SUCCESS("Seeding completed!"))
