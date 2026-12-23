# Toll-collection app (Django)

A Django web app for toll payments: users register a car, keep a balance and pay tolls; an admin page lists transactions.

## Notes

- The “Add transactions” changes were contributed by @aparna2004 (Aparna Sathyamurthi Thambu); see [`../NOTICE.md`](../NOTICE.md).

## Files

- [`TheTollApp/`](TheTollApp/): Django project (`TollApp` settings, `apis` app with `Profile` and `Transaction` models, templates, stylesheet)

## Run

- `pip install django python-dotenv`, then in `TheTollApp/`: copy `.env.example` to `.env`, `python manage.py migrate` and `python manage.py runserver`.
