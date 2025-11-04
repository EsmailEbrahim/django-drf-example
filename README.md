# 🧠 Django REST Framework Reference Project

A complete, production-ready Django REST Framework (DRF) template you can reuse for any new project.

---

## 🚀 Features

✅ Django 5 + DRF
✅ JWT + Token Auth
✅ Pagination, Filtering, Search
✅ CORS setup (for React/Vue/Angular)
✅ Swagger & ReDoc API Docs
✅ .env and environment separation
✅ SQLite (default) or Postgres ready
✅ Custom ViewSets, Serializers, and Permissions

---

## 🧩 Installation

### 1️⃣ Clone the repo
```bash
git  clone  https://github.com/yourusername/django-rest-reference.git
cd  django-rest-reference
```

2️⃣ Create a virtual environment
```bash
python  -m  venv  venv
source  venv/bin/activate  # Linux/macOS
venv\Scripts\activate  # Windows
```

3️⃣ Install dependencies
```bash
pip  install  -r  requirements.txt
```

4️⃣ Setup environment
```bash
cp  .env.example  .env
```
Edit `.env` with your own values (e.g. secret key, database credentials).

5️⃣ Run migrations

```bash
python  manage.py  migrate
```

6️⃣ Create a superuser
```bash
python  manage.py  createsuperuser
```

7️⃣ Run the server
```bash
python  manage.py  runserver
```  

## 🔑 API Authentication

### Obtain JWT token:

```swift
POST /api/token/
{
"username": "youruser",
"password": "yourpassword"
}
```

### Refresh JWT token:

```swift
POST /api/token/refresh/
{
	"refresh": "your_refresh_token"
}
```

Use the access token in headers:
```makefile
Authorization: Bearer <access_token>
```

## 🧭 API Docs

- Swagger UI → http://localhost:8000/swagger/
- ReDoc UI → http://localhost:8000/redoc/

## 🧰 Useful Commands

| Command | Description |
| ---------------------------------- | ------------------------ |
| `python manage.py makemigrations` | Create new migrations |
| `python manage.py migrate` | Apply migrations |
| `python manage.py runserver` | Start development server |
| `python manage.py createsuperuser` | Create admin user |

## 📂 App Overview

-  `blog/models.py` → Models for `Post` and `Comment`

-  `blog/serializers.py` → Serializers for data validation & transformation

-  `blog/views.py` → DRF ViewSets with custom actions

-  `blog/urls.py` → API routes using DRF router

-  `project/settings.py` → Configurable with `.env`

## 🧱 Example API Routes

| Endpoint | Method | Description |
| -------------------------- | -------------- | ------------------------------- |
| `/api/posts/` | GET/POST | List or create posts |
| `/api/posts/{id}/` | GET/PUT/DELETE | Retrieve, update or delete post |
| `/api/posts/{id}/publish/` | POST | Publish a post |
| `/api/comments/` | GET/POST | Manage comments |
| `/api/token/` | POST | Get JWT token |
| `/api/token/refresh/` | POST | Refresh JWT token |

---

## 🐳 Docker Setup
Easily run the project in containers.

### Build and Run
```bash
docker compose up --build
```

### Access
- API → http://localhost:8000/api/
- Swagger Docs → http://localhost:8000/swagger/
- PostgreSQL → accessible on port `5432`

### Run Commands
```bash
docker compose exec web python manage.py migrate
docker compose exec web python manage.py createsuperuser
```
#### To stop:
```bash
docker compose down
```

## 🧰 Common Docker Commands

| Command                        | Description                       |
| ------------------------------ | --------------------------------- |
| `docker compose up`            | Start containers                  |
| `docker compose up --build`    | Build and start fresh             |
| `docker compose down`          | Stop and remove containers        |
| `docker compose down -v`       | Remove containers **and volumes** |
| `docker compose exec web bash` | Enter Django container            |
| `docker compose logs -f web`   | View logs                         |

## 🌐 Optional: Development Setup (Hot Reloading)
If you want auto-reload in dev mode, modify `docker-compose.yml`’s `web` command:
```yaml
command: python manage.py runserver 0.0.0.0:8000
```

Then rebuild and run:
```bash
docker compose up --build
```

---

## 🧠 License
MIT License © 2025 EsmailEbrahim

---