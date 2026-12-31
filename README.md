# Django E-Commerce API

A RESTful e-commerce back end built with Django, Django REST Framework and PostgreSQL, with token authentication. Users can browse items, manage a shopping cart and check out.

![The items endpoint in the Django REST Framework browser view](./docs/screenshot.png)

**Deployed API:** https://cp-ecom-proj.onrender.com

## Features

- Register, log in, log out, and view or update your account (token auth)
- Browse all items, filter by category (case-insensitive), and view a single item. No login needed.
- A cart per user, created on registration
- Add items to the cart (adding the same item again increases its quantity), change quantities, remove items, and check out (which empties the cart)
- Users can only see and change their own cart items

## Data model

- `Client`: the user account
- `Item`: name, price and category
- `Cart`: one per client
- `Cart_item`: a cart, an item and a quantity

## API overview

All routes are under `/api/v1/`. Authenticated requests send `Authorization: Token <key>`.

| Method | Path | Auth | Purpose |
|---|---|---|---|
| POST | `/auth/register/` | No | Create an account, cart and token |
| POST | `/auth/login/` | No | Log in |
| POST | `/auth/logout/` | Yes | Log out |
| GET, PATCH | `/users/me/` | Yes | View or update your account |
| GET | `/items/` | No | List items (`?category=<name>` to filter) |
| GET | `/items/<id>/` | No | One item |
| GET | `/cart/` | Yes | Your cart and total price |
| POST | `/cart/checkout/` | Yes | Check out and empty the cart |
| GET, POST | `/cart-items/` | Yes | List or add cart items |
| GET, PATCH, DELETE | `/cart-items/<id>/` | Yes | One cart item (quantity must be 1 or more) |

## Tech stack

- Django and Django REST Framework
- PostgreSQL (psycopg 3)
- Gunicorn with Uvicorn workers, WhiteNoise
- Docker and Docker Compose for local development
- Deployed on Render (`render.yaml`)

## Run it locally

From the `ecom_proj` folder, with Docker:

```sh
docker compose up -d --build
```

This starts a PostgreSQL database (`ecom_db`) and the Django server.

Without Docker, run `./db_set_up.sh` to set up a local PostgreSQL database, then install `requirements.txt` and start the server with `python manage.py runserver`.

## Tests

The project has 47 automated tests in `ecom_proj/tests`, covering auth, items, carts and permissions:

```sh
python manage.py test
```

## About this project

Built as an assessment project for Code Platoon's software engineering program.
