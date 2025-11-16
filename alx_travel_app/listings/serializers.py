from rest_framework import serializers
from .models import Listing, Booking


class ListingSerializer(serializers.ModelSerializer):
    host = serializers.SlugRelatedField(
        read_only=True,
        slug_field="username"
    )

    class Meta:
        model = Listing
        fields = [
            "property_id",
            "name",
            "description",
            "location",
            "price_per_night",
            "host",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["property_id", "host", "created_at", "updated_at"]


class BookingSerializer(serializers.ModelSerializer):
    listing = serializers.SlugRelatedField(
        read_only=True,
        slug_field="name"
    )
    user = serializers.SlugRelatedField(
        read_only=True,
        slug_field="username"
    )

    class Meta:
        model = Booking
        fields = [
            "booking_id",
            "listing",
            "user",
            "start_date",
            "end_date",
            "total_price",
            "status",
            "created_at",
        ]
        read_only_fields = ["booking_id", "listing", "user", "created_at"]

    def validate(self, data):
        """Ensure end_date is after start_date."""
        start_date = data.get("start_date")
        end_date = data.get("end_date")
        if start_date and end_date and end_date <= start_date:
            raise serializers.ValidationError("End date must be after start date.")
        return data
