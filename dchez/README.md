# D'Chez

    python -m venv venv
    source venv/bin/activate          # Windows: venv\Scripts\activate
    pip install -r requirements.txt
    export DEBUG=1                    # Windows PowerShell: $env:DEBUG="1"
    python manage.py makemigrations shop
    python manage.py migrate
    python manage.py createsuperuser  # the owner's login
    python manage.py runserver

Site: http://127.0.0.1:8000  Owner: http://127.0.0.1:8000/admin
In the admin, fill in About, Services (prices), Reviews, and add Designs, several Hero photos/videos (they rotate on the front page), and view Orders.

## Before going live
- Set SECRET_KEY and ALLOWED_HOSTS, leave DEBUG unset, use HTTPS.
- Run collectstatic and have the web server serve /static/ and /media/ (needed when DEBUG is off).
- Add rate limiting and upload size limits at the web server.
