# Movie Recommendation Review System

A Django-based movie recommendation and review system where users can browse movies, view movie details, watch trailers, add reviews, and comment on movies.

---

## About the Project

Movie Recommendation Review System is a web application built using the Django framework.  
The main purpose of this project is to provide a platform where users can explore movies and share their opinions through reviews and comments.

This project includes user authentication, movie details, posters, trailer links, review posting, profile editing, and movie data imported from the TMDB dataset.

---

## Features

- User registration
- User login and logout
- Edit user profile
- Add movies
- Update movie details
- Delete movies
- View movie details
- Movie poster display
- Trailer link support
- Trailer thumbnail support
- Add movie reviews
- Add comments to reviews
- TMDB movie dataset integration
- Responsive user interface

---

## Screenshots

### Home Page

![Home Page](screenshots/home.png)

### About Page

![About Page](screenshots/about.png)

### Login Page

![Login Page](screenshots/login.png)

### Register Page

![Register Page](screenshots/register.png)

### Movie Detail Page

![Movie Detail Page](screenshots/movie-detail.png)

### Review Page

![Review Page](screenshots/review.png)

---

## Tech Stack

- Python
- Django
- HTML
- CSS
- JavaScript
- Bootstrap
- SQLite

---

## Project Structure

```text
movie-recommendation-review-system/
│
├── cinemaproject/
│   ├── __init__.py
│   ├── settings.py
│   ├── urls.py
│   ├── asgi.py
│   └── wsgi.py
│
├── critic/
│   ├── migrations/
│   ├── management/
│   │   └── commands/
│   ├── __init__.py
│   ├── admin.py
│   ├── apps.py
│   ├── forms.py
│   ├── models.py
│   ├── urls.py
│   └── views.py
│
├── static/
│   └── assets/
│
├── templates/
│   ├── add.html
│   ├── add_review.html
│   ├── base.html
│   ├── cinema_detail.html
│   ├── delete.html
│   ├── detail.html
│   ├── edit_profile.html
│   ├── index.html
│   ├── login.html
│   ├── register.html
│   ├── review.html
│   └── update.html
│
├── screenshots/
│   ├── home.png
│   ├── about.png
│   ├── login.png
│   ├── register.png
│   ├── movie-detail.png
│   └── review.png
│
├── manage.py
├── tmdb_5000_movies.csv
├── .gitignore
└── README.md