# Music app (Django)

A Django music site styled after Spotify: sign-up, login, search and profile pages.

## Notes

- The worksheet for this exercise is not on Drive.

## Files

- [`spotify_clone/`](spotify_clone/): project settings and URLs
- [`music/`](music/): the app: views and URLs (`models.py` is empty)
- [`templates/`](templates/): index, login, sign-up, music, search and profile pages
- [`static/`](static/): stylesheets
- [`requirements.txt`](requirements.txt)

## Run

- `pip install -r requirements.txt`, copy `.env.example` to `.env` and set `RAPIDAPI_KEY`, `python manage.py migrate`, `python manage.py runserver`.
