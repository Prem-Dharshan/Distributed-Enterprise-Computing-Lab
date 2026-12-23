# Ticket booking (Django REST)

A Django CRUD application for stage events, their shows and ticket bookings, with a per-show summary of tickets booked.

## Index

| # | Task | Answer | Status |
|---|---|---|---|
| 1 | Create a CRUD application for stage events that have many shows, where tickets can be booked for each show. | [`ticket_booking/booking/models.py`](ticket_booking/booking/models.py), [`ticket_booking/booking/views.py`](ticket_booking/booking/views.py), [`ticket_booking/booking/serializers.py`](ticket_booking/booking/serializers.py) | Not run here |

1 tasks; 1 have an answer in this folder.

## Tasks

### 1

Create a CRUD application for stage events that have many shows, where tickets can be booked for each show. Display the event details, and show customers a summary of how many tickets are booked for each show. Tables: `stage_event` (name, detail, organizer), `stage_event_show` (start and end time, event) and `ticket_booking` (price, customer, number of seats, show).

**Answer:** [`ticket_booking/booking/models.py`](ticket_booking/booking/models.py), [`ticket_booking/booking/views.py`](ticket_booking/booking/views.py), [`ticket_booking/booking/serializers.py`](ticket_booking/booking/serializers.py)

## Files

- [`ticket_booking/`](ticket_booking/): Django project; the `booking` app has the models, serializers, views and two templates

## Documents

- [`worksheet.pdf`](worksheet.pdf): the problem sheet

## Run

- `pip install -r ticket_booking/requirements.txt`, then in `ticket_booking/`: copy `.env.example` to `.env`, `python manage.py migrate` and `python manage.py runserver`.
