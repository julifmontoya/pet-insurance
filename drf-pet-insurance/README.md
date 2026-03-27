# Pet Insurance API
A Django-based REST API for managing pet registrations and insurance claims.

## Tech Stack
- Python
- Django
- Django Rest Framework
- Sqlite
- SimpleJWT

## 📚 Docs
`GET /v1/docs/`

## 🔐 Registration/Login 
### Register a New Account
`POST /v1/register/`

### Login
`POST /v1/login/`

```json
{
  "email": "test@test.com",
  "password": "123456"
}
```

## 🐾 Pet Management
###  Update findings
`POST /v1/pets/create/`
```http
{
    "name": "ORUS",
    "species": "CAT",
    "birth_date": "2026-03-03"
}
```

## 📑 Claims Workflow
###  1. Submit a Claim
`POST /v1/claims/create/`
```http
{
  "pet": "1",
  "invoice_date": "2026-03-29",
  "date_of_event": "2026-03-29",
  "amount": 150.00
}
```

###  Review & Approval (Staff Only)
Note: These actions require the user to have the SUPPORT role assigned via the Django Admin panel.

### Review Claim
`POST /v1/claims/<id>/review/`

### Approve Claim
`POST /v1/claims/<id>/approve/`

### Reject Claim
`POST /v1/claims/<id>/reject/`

## .env
```http
SECRET_KEY=
DEBUG=True
```

## Run locally
- python -m venv .venv
- .venv\Scripts\activate
- pip install -r requirements.txt
- python manage.py createsuperuser
- python manage.py collectstatic
- python manage.py makemigrations 
- python manage.py migrate
- python manage.py runscript create_data
- python manage.py runserver

## TEST
- python manage.py test     