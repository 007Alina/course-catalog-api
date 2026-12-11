# Course Catalog API

A FastAPI backend for a course catalog with PostgreSQL, REST, GraphQL, JWT authentication, and role-based access control.

## 1. Project setup

### Requirements

- Python 3.11+
- PostgreSQL
- A virtual environment

### Install dependencies

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```

### Environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql+psycopg://catalog_app:YOUR_PASSWORD@localhost:5432/course_catalog
SECRET_KEY=YOUR_SECRET_KEY_AT_LEAST_32_CHARACTERS_LONG
ACCESS_TOKEN_MINUTES=15
SQL_ECHO=false
GRAPHQL_INTROSPECTION=true
```

Generate a secret key instead of using a predictable value. For example:

```powershell
python -c "import secrets; print(secrets.token_urlsafe(48))"
```

Never commit `.env` or publish the real secret key. Use `.env.example` as a template.

### Database setup

Run the migrations:

```powershell
alembic upgrade head
```

Check that the database schema matches the migrations:

```powershell
alembic check
```

Create the demonstration users:

```powershell
python seed_users.py
python check_users.py
```

### Run the API

```powershell
uvicorn main:app --reload
```

Useful URLs:

- REST documentation: http://localhost:8000/docs
- GraphQL: http://localhost:8000/graphql
- API root: http://localhost:8000/

### Demonstration accounts

| Role | Email | Password |
|---|---|---|
| Admin | admin@example.com | admin-demo-password |
| Student | aigerim@example.com | aigerim-demo-pass |
| Student | daniyar@example.com | daniyar-demo-pass |
| Student | asel@example.com | asel-demo-password |

These are demonstration credentials only. Do not reuse them for real accounts.

---

## 2. Authentication and access control

### Users and password storage

The `users` table stores:

- User ID
- Email
- Password hash
- Role (`student` or `admin`)
- Optional student ID

Migration `0003_create_users.py` creates the table and its constraints.

Passwords are hashed using Argon2id through `pwdlib`. Plaintext passwords are never stored in the database.

The database also en