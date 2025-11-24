"""Designing a Concert Ticket Booking System
Requirements
The concert ticket booking system should allow users to view available concerts and their seating arrangements.
Users should be able to search for concerts based on various criteria such as artist, venue, date, and time.
Users should be able to select seats and purchase tickets for a specific concert.
The system should handle concurrent booking requests to avoid double-booking of seats.
The system should ensure fair booking opportunities for all users.
The system should handle payment processing securely.
The system should generate booking confirmations and send them to users via email or SMS.
The system should provide a waiting list functionality for sold-out concerts.
Classes, Interfaces and Enumerations
The Concert class represents a concert event, with properties such as ID, artist, venue, date and time, and a list of seats.
The Seat class represents a seat in a concert, with properties like ID, seat number, seat type, price, and status. It provides methods to book and release a seat.
The SeatType enum represents the different types of seats available, such as regular, premium, and VIP.
The SeatStatus enum represents the status of a seat, which can be available, booked, or reserved.
The Booking class represents a booking made by a user for a specific concert and seats. It contains properties such as ID, user, concert, seats, total price, and status. It provides methods to confirm and cancel a booking.
The BookingStatus enum represents the status of a booking, which can be pending, confirmed, or cancelled.
The User class represents a user of the concert ticket booking system, with properties like ID, name, and email.
The ConcertTicketBookingSystem class is the central component of the system. It follows the Singleton pattern to ensure a single instance of the system. It manages concerts, bookings, and provides methods to add concerts, search concerts, book tickets, and cancel bookings.
The SeatNotAvailableException is a custom exception used to handle cases where a seat is not available for booking."""
from enum import Enum
import threading
class SeatType(Enum):
    REGULAR = "Regular"
    PREMIUM = "Premium"
    VIP = "VIP"
class SeatStatus(Enum):
    AVAILABLE = "Available"
    BOOKED = "Booked"
    RESERVED = "Reserved"
class Seat:
    def __init__(self, seat_id, seat_number, seat_type: SeatType, price):
        self.seat_id = seat_id
        self.seat_number = seat_number
        self.seat_type = seat_type
        self.price = price
        self.status = SeatStatus.AVAILABLE
        self.lock = threading.Lock()
    def book(self):
        with self.lock:
            if self.status == SeatStatus.AVAILABLE:
                self.status = SeatStatus.BOOKED
                return True
            else:
                return False
    def release(self):
        with self.lock:
            if self.status == SeatStatus.BOOKED:
                self.status = SeatStatus.AVAILABLE
                return True
            else:
                return False
class Concert:
    def __init__(self, concert_id, artist, venue, date_time, seats):
        self.concert_id = concert_id
        self.artist = artist
        self.venue = venue
        self.date_time = date_time
        self.seats = seats  # List of Seat objects
class BookingStatus(Enum):
    PENDING = "Pending"
    CONFIRMED = "Confirmed"
    CANCELLED = "Cancelled"
class Booking:
    def __init__(self, booking_id, user, concert, seats):
        self.booking_id = booking_id
        self.user = user
        self.concert = concert
        self.seats = seats  # List of Seat objects
        self.total_price = sum(seat.price for seat in seats)
        self.status = BookingStatus.PENDING
    def confirm(self):
        for seat in self.seats:
            if not seat.book():
                self.cancel()
                raise Exception("Seat not available")
        self.status = BookingStatus.CONFIRMED
    def cancel(self):
        for seat in self.seats:
            seat.release()
        self.status = BookingStatus.CANCELLED
class User:
    def __init__(self, user_id, name, email):
        self.user_id = user_id
        self.name = name
        self.email = email
class SeatNotAvailableException(Exception):
    pass
class ConcertTicketBookingSystem:
    _instance = None
    _lock = threading.Lock()
    def __new__(cls, *args, **kwargs):
        with cls._lock:
            if not cls._instance:
                cls._instance = super(ConcertTicketBookingSystem, cls).__new__(cls)
        return cls._instance
    def __init__(self):
        self.concerts = []  # List of Concert objects
        self.bookings = []  # List of Booking objects
    def add_concert(self, concert: Concert):
        self.concerts.append(concert)
    def search_concerts(self, artist=None, venue=None, date_time=None):
        results = self.concerts
        if artist:
            results = [c for c in results if c.artist == artist]
        if venue:
            results = [c for c in results if c.venue == venue]
        if date_time:
            results = [c for c in results if c.date_time == date_time]
        return results
    def book_tickets(self, user: User, concert_id, seat_numbers):
        concert = next((c for c in self.concerts if c.concert_id == concert_id), None)
        if not concert:
            raise ValueError("Concert not found")
        seats_to_book = []
        for seat_number in seat_numbers:
            seat = next((s for s in concert.seats if s.seat_number == seat_number), None)
            if seat and seat.status == SeatStatus.AVAILABLE:
                seats_to_book.append(seat)
            else:
                raise SeatNotAvailableException(f"Seat {seat_number} is not available")
        booking = Booking(len(self.bookings) + 1, user, concert, seats_to_book)
        booking.confirm()
        self.bookings.append(booking)
        return booking
    def cancel_booking(self, booking_id):
        booking = next((b for b in self.bookings if b.booking_id == booking_id), None)
        if booking and booking.status == BookingStatus.CONFIRMED:
            booking.cancel()
        else:
            raise ValueError("Booking not found or cannot be cancelled")
# Example usage:
if __name__ == "__main__":
    system = ConcertTicketBookingSystem()
    seats = [Seat(i, f"A{i}", SeatType.REGULAR, 50) for i in range(1, 101)]
    concert = Concert(1, "The Beatles", "Madison Square Garden", "2024-12-31 20:00", seats)
    system.add_concert(concert)
    user = User(1, "ray","ray@gmail.com")
    try:
        booking = system.book_tickets(user, 1, ["A1", "A2", "A3"])
        print(f"Booking confirmed with ID: {booking.booking_id}, Total Price: {booking.total_price}")
    except SeatNotAvailableException as e:
        print(e)