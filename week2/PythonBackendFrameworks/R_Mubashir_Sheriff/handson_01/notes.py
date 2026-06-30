# notes.py - Hands-On 1

# --- Task 1: Request-response cycle ---
# GET /api/courses/ journey through Django:
# 1. Browser sends the HTTP request to the dev server.
# 2. Django's URL router (urls.py) matches the path to a view function.
# 3. The view runs, talks to the Model layer which queries Postgres/MySQL.
# 4. View packages the data into a Response (here, JSON) and sends it back.
#
# Middleware sits between the request coming in and the view being called
# (and again on the way out, before the response reaches the browser). It's
# basically a chain of functions that can inspect/modify the request or
# response. Two built-in ones:
# - SecurityMiddleware: adds security headers, redirects to HTTPS etc.
# - SessionMiddleware: attaches session data to the request so views can
#   use request.session.
#
# WSGI vs ASGI: WSGI is the older, synchronous standard for Python web apps -
# one request handled at a time per worker. ASGI supports async/await and
# things like websockets. Django uses WSGI by default (wsgi.py) but ships
# asgi.py too, you switch to ASGI when you need async views, websockets, or
# long-lived connections.
#
# MVC -> MVT mapping in Django:
# Model    -> Model (same thing, defines DB schema)
# View     -> Template (the HTML/response rendering part)
# Controller -> View (the Python function/class handling the request logic)
# confusing naming but that's Django for you.


def hello_view_placeholder():
    pass
