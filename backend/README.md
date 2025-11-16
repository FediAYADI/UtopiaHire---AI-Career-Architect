# UtopiaHire Backend API (Django)

Backend server for UtopiaHire platform built with Django, Django REST Framework, and PostgreSQL.

## Features

- RESTful API for job listings and applications
- PostgreSQL database for data persistence
- Input validation and error handling
- CORS support for frontend integration
- Django admin interface for data management
- Environment-based configuration

## Prerequisites

- Python 3.8 or higher
- PostgreSQL 12 or higher
- pip

## Installation

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Set up PostgreSQL database:
```bash
# Create database
createdb utopiahire

# Or using psql
psql -U postgres
CREATE DATABASE utopiahire;
\q
```

3. Database configuration:
   - **Development**: Uses SQLite by default (no setup required)
   - **Production**: Configure PostgreSQL in `utopiahire/settings.py`
   
   For PostgreSQL setup:
   ```python
   DATABASES = {
       'default': {
           'ENGINE': 'django.db.backends.postgresql',
           'NAME': 'utopiahire',
           'USER': 'postgres',
           'PASSWORD': 'your_password',
           'HOST': 'localhost',
           'PORT': '5432',
       }
   }
   ```

4. Run migrations:
```bash
python manage.py makemigrations
python manage.py migrate
```

5. Create superuser (optional):
```bash
python manage.py createsuperuser
```

6. Load sample data:
```bash
python load_sample_data.py
```

## Running the Server

Development mode:
```bash
python manage.py runserver
```

Server will start on `http://localhost:8000`

Production mode:
```bash
python manage.py runserver 0.0.0.0:8000
```

## API Endpoints

### Jobs

- `GET /api/jobs/` - Get all jobs (with optional query filters)
  - Query params: `search`, `location`, `type`
- `GET /api/jobs/:id/` - Get job by ID
- `POST /api/jobs/` - Create new job (requires all fields)
- `PUT /api/jobs/:id/` - Update job
- `DELETE /api/jobs/:id/` - Delete job

### Applications

- `GET /api/applications/` - Get all applications
- `GET /api/applications/:id/` - Get application by ID
- `POST /api/applications/` - Submit new application
  - Body: `name`, `email`, `subject`, `message`
- `PATCH /api/applications/:id/` - Update application
- `DELETE /api/applications/:id/` - Delete application

### Health Check

- `GET /api/health` - Server health status

## Example Requests

### Get all jobs
```bash
curl http://localhost:8000/api/jobs/
```

### Search jobs
```bash
curl "http://localhost:8000/api/jobs/?search=developer&location=remote&type=fulltime"
```

### Submit application
```bash
curl -X POST http://localhost:8000/api/applications/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "subject": "Job Application",
    "message": "I am interested in applying for the position."
  }'
```

## Django Admin

Access the admin interface at: `http://localhost:8000/admin/`

Login with the superuser credentials created earlier to manage jobs and applications.

## Database Schema

### jobs
- id (Primary Key)
- title, company, location, type
- description, salary
- skills (JSON field)
- created_at, updated_at

### applications
- id (Primary Key)
- name, email, subject, message
- status (choices: pending, reviewed, contacted, archived)
- created_at, updated_at

## Development

The project uses:
- **Django** - Web framework
- **Django REST Framework** - RESTful API framework
- **PostgreSQL** - Database
- **psycopg2** - PostgreSQL adapter
- **django-cors-headers** - CORS middleware

## Deployment

For production deployment:

1. Set `DEBUG = False` in settings
2. Configure `ALLOWED_HOSTS` properly
3. Use environment variables for sensitive data
4. Set up proper database backups
5. Configure reverse proxy (nginx)
6. Use environment-specific CORS origins
7. Set up static files serving

### Deploy to platforms:

- **Heroku**: Use `Procfile` and configure PostgreSQL addon
- **Railway**: Connect GitHub repo, add PostgreSQL service
- **Render**: Connect GitHub repo, add PostgreSQL database
- **DigitalOcean**: Use App Platform or Droplet

## License

MIT
