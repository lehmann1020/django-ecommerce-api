from django.http import HttpResponse

REPO_URL = "https://github.com/lehmann1020/django-ecommerce-api"

# (method, path, needs a token, what it does)
ENDPOINTS = [
    ("POST", "/api/v1/auth/register/", False, "Create an account, a cart and a token"),
    ("POST", "/api/v1/auth/login/", False, "Log in and get your token"),
    ("POST", "/api/v1/auth/logout/", True, "Log out"),
    ("GET, PATCH", "/api/v1/users/me/", True, "View or update your account"),
    ("GET", "/api/v1/items/", False, "List items (add ?category=Electronics to filter)"),
    ("GET", "/api/v1/items/&lt;id&gt;/", False, "One item"),
    ("GET", "/api/v1/cart/", True, "Your cart and its total price"),
    ("POST", "/api/v1/cart/checkout/", True, "Check out and empty the cart"),
    ("GET, POST", "/api/v1/cart-items/", True, "List or add cart items"),
    ("GET, PATCH, DELETE", "/api/v1/cart-items/&lt;id&gt;/", True, "One cart item"),
]

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>E-Commerce API</title>
<style>
  body {{ font-family: system-ui, sans-serif; max-width: 760px; margin: 40px auto; padding: 0 20px; color: #1f2937; line-height: 1.5; }}
  h1 {{ margin-bottom: 4px; }}
  h2 {{ margin-top: 32px; font-size: 1.15rem; }}
  table {{ border-collapse: collapse; width: 100%; font-size: 0.92rem; }}
  th, td {{ text-align: left; padding: 6px 10px; border-bottom: 1px solid #e5e7eb; vertical-align: top; }}
  code, pre {{ font-family: ui-monospace, Menlo, monospace; font-size: 0.88rem; }}
  pre {{ background: #f3f4f6; padding: 12px; border-radius: 6px; overflow-x: auto; }}
  .note {{ color: #6b7280; font-size: 0.9rem; }}
  .scroll {{ overflow-x: auto; }}
  p {{ overflow-wrap: anywhere; }}
</style>
</head>
<body>
<h1>Matthew Lehmann Code Platoon E-Commerce Project</h1>
<p>A RESTful e-commerce API built with Django, Django REST Framework and PostgreSQL.
Browse items, manage a shopping cart and check out, with token authentication.
Code and full documentation: <a href="{repo}">{repo}</a></p>

<h2>Try it</h2>
<p>Listing items needs no login:</p>
<pre>curl "https://cp-ecom-proj.onrender.com/api/v1/items/?category=Electronics"</pre>
<p>Or <a href="/api/v1/items/">open the items list in your browser</a>.</p>
<p class="note">This runs on a free Render plan, which sleeps when idle. The first request can take about 20 seconds.</p>

<h2>Endpoints</h2>
<p>Send <code>Authorization: Token &lt;key&gt;</code> on the routes marked "Token".</p>
<div class="scroll">
<table>
<tr><th>Method</th><th>Path</th><th>Auth</th><th>Purpose</th></tr>
{rows}
</table>
</div>
</body>
</html>
"""


def home(request):
    rows = "\n".join(
        f"<tr><td>{method}</td><td><code>{path}</code></td>"
        f"<td>{'Token' if token else 'None'}</td><td>{purpose}</td></tr>"
        for method, path, token, purpose in ENDPOINTS
    )
    return HttpResponse(PAGE.format(repo=REPO_URL, rows=rows))
