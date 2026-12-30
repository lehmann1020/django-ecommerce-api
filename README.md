# DJANGO API Assessment

![Alt Text](./resources/ecom.png)

In this assessment you will create an E-commerce RESTful API with Django, Django REST Framework, and PostgreSQL. This API will have CRUD and Token authentication capabilities.

## Important Grading Information

- You need to get a 70% or higher to pass.
- Your RESTful API **SHOULD BE DEPLOYED** on Render (Deployment is worth 20% of your Grade)
- There will be one retake available for this assessment.
  - 5% penalty: If you complete and submit the retake within one week of receiving your grade.
  - 10% penalty: If you complete and submit the retake afterwards.
- 50% of the student body will be chosen at random for a technical interview regarding their project. You may be asked to explain your code or to replicate the functionality of a portion of it.
  - Failing the technical interview results in a failure of the assessment, regardless of your autograder score.
  - The retake rules above apply to a failed technical interview.

## Rules / Process

- You may only use documentation, such as the Django and Django REST Framework (DRF) documentation, along with the course notes and cheat sheets.
- **The use of AI assistance of any kind is forbidden for this assessment.** This includes coding agents, chat assistants, inline AI code completion, and AI generated search summaries.
- This assessment is not to be completed with the help of other students/individuals.

## Scenario

Code Platoon wants to create an E-Commerce site that will offer new Code Platoon students a one stop shop for different material and equipment they may need to better prepare them for their career. Code Platoon has given us a `JSON` file holding the `items` they would like to be able to sell upon launching their online store and has tasked you with creating the Back-End API for this full-stack application.

## Requirements

**Un-authenticated users should be able to view items within this shop, as well as register and log in, but everything else should require authentication.**

Authenticated requests send their token in the `Authorization` header as `Token <key>`. Every URL below begins with `http://127.0.0.1:8000`.

- Clients will be able to `register`, `log in`, `log out`, and confirm and update their information.

| Action | Method | URL | Name | Success | Failure |
| ------ | ------ | --- | ---- | ------- | ------- |
| Register | `POST` | `/api/v1/auth/register/` | `register` | `201` | `400` |
| Log in | `POST` | `/api/v1/auth/login/` | `login` | `200` | `400`, `401` |
| Log out | `POST` | `/api/v1/auth/logout/` | `logout` | `204` | `401` |
| Get my information | `GET` | `/api/v1/users/me/` | `me` | `200` | `401` |
| Update my information | `PATCH` | `/api/v1/users/me/` | `me` | `200` | `400`, `401` |


> register will create a user, the user's cart, and the user's token


- Clients will be able to view all items, filter them by category, and view a single item.

| Action | Method | URL | Name | Success | Failure |
| ------ | ------ | --- | ---- | ------- | ------- |
| View all items | `GET` | `/api/v1/items/` | `all_items` | `200` | |
| View items by category | `GET` | `/api/v1/items/?category=<str>` | `all_items` | `200` | |
| View a single item | `GET` | `/api/v1/items/<int:item_id>/` | `an_item` | `200` | `404` |

- Clients will be able to view their Cart and its total price, and check out.

| Action | Method | URL | Name | Success | Failure |
| ------ | ------ | --- | ---- | ------- | ------- |
| View my cart and total price | `GET` | `/api/v1/cart/` | `cart` | `200` | `401` |
| Check out | `POST` | `/api/v1/cart/checkout/` | `checkout` | `204` | `401` |

```bash
# checkout will empty the user's cart
```

- Clients will be able to add items to their Cart, view their Cart Items, change the quantity of a Cart Item, and remove a Cart Item.

| Action | Method | URL | Name | Success | Failure |
| ------ | ------ | --- | ---- | ------- | ------- |
| Add an item to my cart | `POST` | `/api/v1/cart-items/` | `cart_items` | `201`, `200` | `400`, `401` |
| View all my Cart Items | `GET` | `/api/v1/cart-items/` | `cart_items` | `200` | `401` |
| View a Cart Item | `GET` | `/api/v1/cart-items/<int:cart_item_id>/` | `cart_item` | `200` | `401`, `404` |
| Set a Cart Item's quantity | `PATCH` | `/api/v1/cart-items/<int:cart_item_id>/` | `cart_item` | `200` | `400`, `401`, `404` |
| Remove a Cart Item | `DELETE` | `/api/v1/cart-items/<int:cart_item_id>/` | `cart_item` | `204` | `401`, `404` |

```bash
# POST body: {"item": <item_id>}
# - if the item is not yet in the cart, a new Cart Item is created with a quantity of 1 and the response is a 201
# - if the item is already in the cart, its Cart Item quantity increases by 1 and the response is a 200

# PATCH body: {"quantity": <int>}
# - the quantity must be 1 or greater, a quantity below 1 is rejected with a 400
# - a Cart Item is only removed with a DELETE request, regardless of its quantity
```

## Deployment

Deploy your API to [Render](https://render.com) as a Web Service from this repository, backed by a Render PostgreSQL database.

When it is live, put its address in the `RENDER_URL` file at the root of this repository (for example `https://my-ecom-api.onrender.com`), commit and push.

Deployment test checks the following: it registers a brand-new user at `<your URL>/api/v1/auth/register/` and logs in as that user at `<your URL>/api/v1/auth/login/`, expecting the same responses as tests 1 and 4. It passes only if your deployed app is running, its migrations have been applied to the Render database, and token authentication works there.

- A free Render service that has gone to sleep is fine: the check waits for it to wake up.
- Render redeploys when you push, so the check can run before your latest deploy has finished. If test 47 fails only because the deploy was still in progress, re-run the *Grade and submit assessment* workflow from the Actions tab once it is live.
- This test cannot be ran with `python manage.py test`. It calls your live site, not your local code.

## Docker Compose Set Up

The docker network has been built out for you. Once you are within `ecom_proj` you'll be able to run:

```bash
docker compose up -d --build
```

As a result you'll have a PostgreSQL Database named `ecom_db` and a Django Container running the Django Server.

## Local Database Set Up

Within the `ecom_proj` directory execute `db_set_up.sh` this will ensure that PostgreSQL is running within your machine and that the appropriate database is connected. Run it with:

```bash
./db_set_up.sh
```

## Test Details

Each test is located within its own file and holds a description of the behavior it's expecting from your product. Further details for each test are found within the docstring at the top of that test file. Please go through each test case and take the time to read them before attempting to code the next feature. The test suite is designed to run from top to bottom.

Run each test individually with the following command:

```bash
python manage.py test tests.<name_of_test_file> #<== Notice this uses python's dot notation to describe the path
```

Run all of the tests with the following command:

```bash
python manage.py test
```

**If you run into issues running all of the tests at once, run them individually and treat the individual results as your source of truth. The autograder runs each test individually.**
