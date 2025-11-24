import streamlit as st
from typing import List
from concert import ConcertTicketBookingSystem, User, SeatStatus

# Initialize or get the singleton system
system = ConcertTicketBookingSystem()

# If no concerts exist (e.g., user imported the module), create a sample concert
if not system.concerts:
    seats = [
        # produce seat numbers A1..A20, B1..B20, etc.
        type('S', (), {})
    ]
    # We'll lazy-create seats using the Seat class from concert module to avoid circular imports
    from concert import Seat, SeatType
    seat_list = []
    seat_id = 1
    rows = ["A", "B", "C", "D", "E"]
    for r in rows:
        for n in range(1, 21):
            stype = SeatType.REGULAR
            price = 50
            if r == "A":
                stype = SeatType.VIP
                price = 150
            elif r == "B":
                stype = SeatType.PREMIUM
                price = 100
            seat_list.append(Seat(seat_id, f"{r}{n}", stype, price))
            seat_id += 1
    from concert import Concert
    concert = Concert(1, "The Beatles", "Madison Square Garden", "2024-12-31 20:00", seat_list)
    system.add_concert(concert)

st.set_page_config(page_title="Concert Booking", layout="wide")
st.title("Concert Ticket Booking")

# Sidebar - user info and search
st.sidebar.header("User & Search")
user_name = st.sidebar.text_input("Name", value="Guest")
user_email = st.sidebar.text_input("Email", value="guest@example.com")
user_id = st.sidebar.number_input("User ID", min_value=1, value=1)

artist_filter = st.sidebar.text_input("Artist filter (optional)")
venue_filter = st.sidebar.text_input("Venue filter (optional)")

concerts = system.search_concerts(artist=artist_filter or None, venue=venue_filter or None)
if not concerts:
    st.warning("No concerts found. Add concerts programmatically in `concert.py` or remove filters.")

concert_options = {f"{c.concert_id} - {c.artist} @ {c.venue} ({c.date_time})": c for c in concerts}
selected_label = st.selectbox("Select a concert", options=list(concert_options.keys())) if concert_options else None
selected_concert = concert_options[selected_label] if selected_label else None

if selected_concert:
    st.subheader(f"{selected_concert.artist} — {selected_concert.venue} — {selected_concert.date_time}")
    # Show seats summary and allow selection
    seats = selected_concert.seats
    # Build a simple table view
    import pandas as pd
    seat_rows = []
    for s in seats:
        seat_rows.append({
            "seat_id": s.seat_id,
            "seat_number": s.seat_number,
            "type": s.seat_type.value,
            "price": s.price,
            "status": s.status.value,
        })
    df = pd.DataFrame(seat_rows)
    # Display at most first 200 seats responsively
    st.dataframe(df)

    # Multiselect for available seats
    available_seats = [s.seat_number for s in seats if s.status == SeatStatus.AVAILABLE]
    selected_seats = st.multiselect("Select seats to book (available only)", options=available_seats)

    if "booked" not in st.session_state:
        st.session_state.booked = []

    if st.button("Book selected seats"):
        if not selected_seats:
            st.error("Choose at least one seat to book.")
        else:
            user = User(int(user_id), user_name, user_email)
            try:
                booking = system.book_tickets(user, selected_concert.concert_id, selected_seats)
                st.success(f"Booking confirmed (ID: {booking.booking_id}). Total: ${booking.total_price}")
                st.session_state.booked.append({
                    "booking_id": booking.booking_id,
                    "concert": selected_concert.artist,
                    "seats": ",".join(selected_seats),
                    "total": booking.total_price,
                })
                # refresh by reloading the page components
                st.experimental_rerun()
            except Exception as e:
                st.error(str(e))

    # Show current bookings in this session
    if st.session_state.booked:
        st.markdown("### Your Bookings (this session)")
        st.table(pd.DataFrame(st.session_state.booked))

else:
    st.info("Select a concert to view seats and make a booking.")

st.markdown("---")
st.markdown("Built on top of the `concert.py` domain module. Edit `concert.py` to add more concerts or change seat layouts.")
