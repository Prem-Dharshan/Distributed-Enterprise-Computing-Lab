# Lab test 1: to-do app (Django)

A Django to-do application written in the first lab test: sign-up and sign-in, a profile, and create, update and delete for to-do items.

## Notes

- `labExam/settings.py` holds Django's generated development `SECRET_KEY` (`django-insecure-…`). Generate a new key before deploying.

## Files

- [`labExam/`](labExam/): Django project: `authentication` app (sign-up, sign-in), `user` app (profile and to-dos, with a signal that creates the profile), templates

## Run

- `pip install django python-dotenv`, then in `labExam/`: copy `.env.example` to `.env`, `python manage.py migrate` and `python manage.py runserver`.
