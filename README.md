# SWADVERSE AI

Premium AI-powered restaurant customer support web application built with Python Flask, SQLite, SQLAlchemy, Tailwind CSS, Bootstrap Icons, AOS, GSAP, Chart.js, and vanilla JavaScript.

## Features

- Futuristic dark glassmorphism UI with neon glow, particles, cursor glow, scroll reveal, animated counters, loading screen, and responsive navigation.
- AI support chatbot with intent-based replies for timings, reservations, menu suggestions, vegan options, pricing, offers, location, allergies, and order tracking.
- Smart menu browsing with categories, search, favorite buttons, add-to-cart UI, and seeded Indian dishes with `Rs.` prices.
- Table booking form with SQLite reservation storage and admin status management.
- Live order tracking UI using Indian sample orders and demo codes `SVA-2048`, `SVA-3141`, and `SVA-7777`.
- Reviews, contact support form, login, signup, forgot password UI, and Flask-Login session handling.
- Admin dashboard with analytics cards, Chart.js charts, booking table, menu add/delete, order updates, offers, review moderation, and CSV export.

## Installation

```bash
python -m venv venv
venv\Scripts\activate
python -m pip install -r requirements.txt
```

## Run The Flask Server

```bash
python app.py
```

Open `http://127.0.0.1:5000` in your browser.

## Database Setup

The app automatically creates `instance/database.db` on first run and seeds users, menu items, offers, reviews, reservations, and orders.

Admin login:

- Email: `admin@swadverse.ai`
- Password: `admin123`

## Folder Explanation

- `app.py` creates the Flask app, registers blueprints, initializes extensions, and seeds demo data.
- `config.py` stores app configuration and the SQLite path.
- `models.py` contains SQLAlchemy models for Users, Admins, Reservations, MenuItems, Orders, Reviews, Offers, and ContactMessages.
- `routes/` contains modular Flask blueprints for auth, chatbot, booking, menu/customer pages, and admin.
- `templates/` contains all customer, auth, AI support, tracking, review, contact, and admin dashboard pages.
- `static/css/` contains main UI, animation, and dashboard styles.
- `static/js/` contains particles, chatbot, order tracking, counters, favorites, cart UI, and charts.
- `instance/` stores the SQLite database.

## Screenshots

Add screenshots of the landing page, AI support page, menu page, booking page, tracking page, and admin dashboard here after running the project.

## Future Improvements

- Connect a real LLM provider for generative support.
- Add payment checkout and a real cart.
- Add email delivery with Flask-Mail SMTP settings.
- Add role-based staff accounts and audit logs.
- Add image uploads for menu items.
- Add automated tests and production deployment config.
