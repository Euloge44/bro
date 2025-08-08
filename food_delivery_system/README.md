# Food Delivery System

A Django 5 + Channels platform for managing clients, restaurants, delivery (livreurs), and admin dashboards.

## Quickstart

1. Ensure Python 3.11+ is installed.
2. Install dependencies:
   - If venv is available, create and activate it, then `pip install -r requirements.txt`.
   - Otherwise, install: `pip install Django channels daphne crispy-bootstrap5 Pillow`.
3. Run migrations and start:

```
python manage.py migrate
python manage.py createsuperuser  # optional; auto superuser also available via fixtures
python manage.py loaddata demo
python manage.py runserver
```

Open http://127.0.0.1:8000/ to login/register.

## Apps

- `users`: custom user model with roles and auth flows
- `client`: client dashboard, browsing restaurants, ordering
- `restaurant`: restaurant management and orders
- `livreur`: delivery management
- `adminpanel`: admin dashboards

## Tech

- Django 5, Channels 4 (ASGI, WebSockets)
- crispy-bootstrap5
- SQLite by default, easily switchable

## Notes

- WebSocket notifications use in-memory channel layer; replace with Redis in production
- Static and media directories are configured; configure a real storage in production