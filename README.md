# Concert Ticket Booking — Streamlit Frontend

This repository contains `concert.py`, a simple domain module for concert/seat/booking logic, and a Streamlit frontend `streamlit_app.py` to view concerts and book seats.

Quick start

1. Create a virtual environment and activate it (Windows PowerShell):

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1
```

2. Install dependencies:

```powershell
pip install -r requirements.txt
```

3. Run the Streamlit app:

```powershell
streamlit run streamlit_app.py
```

Notes

- The Streamlit app uses the singleton `ConcertTicketBookingSystem` from `concert.py`. If no concerts exist, a sample concert is created automatically.
- Bookings made during the Streamlit session are stored in-memory on the singleton object.
- For production or multi-process usage, you should back the state with a database and add proper authentication/payment flows.
