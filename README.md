# Procurement Service

Backend service for automating procurement in retail chains, built with Django and Django REST Framework.

## Project Status

Stage 1 of 8 — project setup complete.

## Tech Stack

- Python 3.14 (local), Python 3.12 (CI)
- Django 5.2 LTS
- Django REST Framework
- djangorestframework-simplejwt (JWT authentication)
- django-filter
- SQLite (stages 1–4), PostgreSQL (stages 7–8)
- GitHub Actions (CI)

## Project Structure

```
procurement-service/
├── .github/
│   └── workflows/
│       └── ci.yml                  # CI pipeline
├── apps/                           # Business applications 
│   ├── orders/                     # Orders and order items
│   │   ├── migrations/           
│   │   │   ├── 0001_initial.py
│   │   │   ├── 0002_initial.py
│   │   │   └── __init__.py 
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_models.py           
│   │   ├── __init__.py        
│   │   ├── admin.py        
│   │   ├── apps.py         
│   │   ├── models.py
│   │   ├── serializers.py       
│   │   ├── urls.py     
│   │   └── views.py
│   ├── products/                   # Products catalog
│   │   ├── migrations/           
│   │   │   ├── 0001_initial.py
│   │   │   ├── 0002_initial.py
│   │   │   └── __init__.py 
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_models.py           
│   │   ├── __init__.py        
│   │   ├── admin.py        
│   │   ├── apps.py         
│   │   ├── models.py
│   │   ├── serializers.py       
│   │   ├── urls.py     
│   │   └── views.py         
│   ├── suppliers/                  # Suppliers (reserved for stage 4)
│   │   ├── migrations/           
│   │   │   └── __init__.py  
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_models.py           
│   │   ├── __init__.py        
│   │   ├── admin.py        
│   │   ├── apps.py         
│   │   ├── models.py
│   │   ├── serializers.py       
│   │   ├── urls.py     
│   │   └── views.py        
│   ├── users/                      # User authentication and registration
│   │   ├── migrations/           
│   │   │   ├── 0001_initial.py
│   │   │   └── __init__.py 
│   │   ├── tests/
│   │   │   ├── __init__.py
│   │   │   └── test_models.py           
│   │   ├── __init__.py        
│   │   ├── admin.py        
│   │   ├── apps.py         
│   │   ├── models.py
│   │   ├── serializers.py       
│   │   ├── urls.py     
│   │   └── views.py                  
│   └── __init__.py   
├── config/                         # Project configuration 
│   └── settings/
│       ├── __init__.py   
│       ├── base.py                 # Shared settings
│       ├── development.py          # Local development (DEBUG=True)
│       └── production.py           # Production (DEBUG=False)
│   ├── __init__.py        
│   ├── asgi.py         
│   ├── urls.py             
│   └── wsgi.py          
├── .env.example                    # Environment variables template
├── .gitignore
├── manage.py
├── README.md
└── requirements.txt 
```

## Getting Started

### 1. Clone the repository and navigate into it:

```bash
git clone git@github.com:oxana-dev/procurement-service.git
cd procurement-service
```

### 2. Create and activate a virtual environment:

Windows (PowerShell):
```bash
python -m venv .venv
.venv\Scripts\activate.ps1
```

macOS / Linux:
```bash
python3 -m venv .venv
source .venv/bin/activate
```
   
### 3. Install dependencies:

```bash
pip install -r requirements.txt
```

### 4. Copy the example environment file and adjust values:

```bash
cp .env.example .env
```

### 5. Apply migrations:

```bash
python manage.py migrate
```

### 6. Run the development server:

```bash
python manage.py runserver
```

## Running Tests

```bash
python manage.py test
```

## Development Stages

- [x] Stage 1 — Project setup
- [x] Stage 2 — Data models
- [ ] Stage 3 — Product import
- [ ] Stage 4 — API views (basic)
- [ ] Stage 5 — Complete backend
- [ ] Stage 6 — Warehouse admin API
- [ ] Stage 7 — Celery tasks
- [ ] Stage 8 — Docker Compose

## License

This project is provided as-is for educational purposes.