# ALX Travel App Backend

This project is a backend implementation of a simplified travel booking platform built with **Django** and **Django REST Framework (DRF)**.  
It includes database models for listings (properties), bookings, and reviews, serializers for API representation, and a management command to seed the database with sample data.

---

## Features

1. **Database Models**
   - `Listing` (Property)
     - UUID primary key
     - Host (User) as ForeignKey, nullable if host is deleted
     - Name, description, location, price per night
     - `created_at` and `updated_at` timestamps
   - `Booking`
     - UUID primary key
     - ForeignKey to `Listing` and `User`
     - Start and end dates, total price, status (`pending`, `confirmed`, `canceled`)
     - Validation ensures `end_date > start_date`
     - `created_at` timestamp
   - `Review`
     - UUID primary key
     - ForeignKey to `Listing` and `User`
     - Rating (1–5), comment, `created_at` timestamp

2. **Serializers (Django REST Framework)**
   - `ListingSerializer`
   - `BookingSerializer`
   - (Ready for API responses and input validation)

3. **Database Seeding**
   - Management command: `python manage.py seed`
   - Automatically creates:
     - Host users
     - Sample listings
   - Easily extendable to generate bookings and reviews

---