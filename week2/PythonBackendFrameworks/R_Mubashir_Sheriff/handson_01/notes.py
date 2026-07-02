# notes.py - Hands-On 1 Python Backend Framework

# Task 1: Understand the Request-Response Cycle

# Step 1:
# The journey of a GET /api/courses/ request:
#
# 1.      Client (Browser, Mobile App, or Tool like Postman)
#           |
#       HTTP Request (GET /api/courses/)
#           |
# 2.      URL Router (urls.py) 
#           |  (Matches the string "/api/courses/" to the correct View function/class)
#           |
# 3.       View (views.py) 
#           |  (Handles the logic. Asks the Model for all course records)
#           |
# 4.      Model (models.py) & ORM 
#           |  (Translates Python code into a SQL query)
#           |
# 5.     Database (e.g., PostgreSQL, SQLite)
#           |  (Returns the raw course data back to the Model)
#           |
# 6.    Serializer / View Formatting 
#           |  (Converts the complex Python model objects into a simple format like JSON)
#           |
# 7.    HTTP Response (JSON)
#           |  (e.g., [{"id": 1, "name": "Intro to Python"}])
#           |
# 8.      Client

# Step 2:
# The middleware sits between the request and the view and between the response and the view. The two common builtin middleware classes in Django are:
# 1. AuthenticationMiddleware: This middleware is responsible for associating users with requests using sessions
# 2. SessionMiddleware: This middleware enables session support, allowing you to store and retrieve data on a per-site-visitor basis.

# Step 3:
# These are python specifications that act as a bridge between web servers and python web applications. They define how a web server perform request, process and response. 
# WSGI (Web Server Gateway Interface) : Is Designed for Synchronous applications, Where one request provides a single response, Example: HTTP Protocols .
# ASGI (Asynchronous Server Gateway Interface) : Is Designed for Asynchronous applications, Where one request can lead to multiple responses. 
# These are for long lived connections such as web sockets along with some other  non-HTTP Protocols.
# By default Django relies on WSGI, but can be configured to use ASGI when handling asynchronous requests. ASGI is a superset of WSGI, meaning that any WSGI application
#  can run on an ASGI server, but not all ASGI applications can run on a WSGI server.

# Step 4: Architectural Patterns
# 1. MVC (Model-View-Controller) Pattern:
# - Model: Manages the application's data, business logic, and rules. It 
#   notifies the View of any data changes.
# - View: The user interface (UI). It renders the HTML along with the 
#   necessary data and components for the user.
# - Controller: Acts as an intermediary between the Model and View. It handles 
#   user inputs (e.g., clicks, form submissions) and updates the Model and View.
#
# 2. MVT (Model-View-Template) Pattern (e.g., Django):
# - Model: Manages data and business logic, exactly like the Model in MVC.
# - View: Acts as the Controller in MVC. It receives user requests, handles 
#   the business logic, and returns the appropriate Template.
# - Template: Acts as the View in MVC. It is the HTML presentation layer 
#   that displays the dynamic data to the user.

