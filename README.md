# Django-Student-Management-API
A RESTful backend API built with Python, Django, and Django REST Framework(DRF) for managing student records with JWT authentication, role based permissions, and query filtering.

__Features__ :

__. Authentication and security:__ Token based authentication using SimpleJWT (access and refresh tokens).

__. Role - Based Permissions:__ Restricts administrative actions (IsAdminUser) while protecting user endpoints (IsAuthenticated).

__. CRUD Operations:__ Full create ,retrieve, update, and delete support for student records linked to user accounts.

. Filtering: Query parameter filtering powered by django-filter.

TECH Stack :

. Language : Python

. Framework: Django, Django REST Framework

. Authentication : djangorestframework-simpleJWT

. Filtering: django-filter

. Database : SQLite(default for development)
