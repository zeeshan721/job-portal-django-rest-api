# HireHub Pakistan — Job Portal

A full-stack Job Portal built with **Django + Bootstrap 5** featuring role-based auth, job management, and application tracking.

## 🚀 Features

### For Job Seekers
- Register & create detailed profile (skills, resume, education)
- Browse & search jobs with filters (location, type, experience, category)
- One-click apply with cover letter + resume upload
- Track application status (Pending → Reviewing → Shortlisted → Hired)
- Withdraw applications

### For Employers  
- Post, edit, and delete job listings
- Dashboard to manage all posted jobs
- View all applicants per job
- Update application status with private notes
- Company profile management

### REST API (JWT Auth)
- `POST /api/token/` — Get JWT tokens
- `POST /api/token/refresh/` — Refresh token
- `GET/POST /api/jobs/` — List & create jobs
- `GET/PUT/DELETE /api/jobs/{id}/` — Job CRUD
- `GET /api/jobs/categories/` — Job categories
- `GET/POST /api/applications/` — Applications
- `GET/PUT/DELETE /api/applications/{id}/` — Application detail

## 🛠️ Tech Stack
- **Backend:** Django 4.2, Django REST Framework, SimpleJWT
- **Frontend:** Bootstrap 5.3, Bootstrap Icons, crispy-forms
- **Database:** SQLite (dev), PostgreSQL ready
- **Deployment:** Render / Railway (Whitenoise + Gunicorn)

## ⚡ Quick Start

```bash
# 1. Clone and setup
git clone <your-repo-url>
cd job_portal

# 2. Virtual environment
python -m venv venv
venv\Scripts\activate  # Windows
source venv/bin/activate  # Mac/Linux

# 3. Install dependencies
pip install -r requirements.txt

# 4. Setup environment
cp .env.example .env
# Edit .env — add your SECRET_KEY

# 5. Database setup
python manage.py migrate
python manage.py createsuperuser

# 6. Run server
python manage.py runserver
```

Visit `http://localhost:8000` 🎉

## 📁 Project Structure
```
job_portal/
├── accounts/         # Custom User model, auth, profiles
├── jobs/             # Job listings, categories, search
│   ├── api_views.py  # DRF ViewSets
│   ├── serializers.py
│   └── api_urls.py
├── applications/     # Apply, track, manage applications
│   ├── api_views.py
│   └── serializers.py
├── templates/        # Bootstrap 5 templates
├── static/           # CSS, JS, images
└── job_portal/       # Settings, main URLs
```

## 🚀 Deploy on Render (Free)
1. Push to GitHub
2. New Web Service on Render
3. Build: `pip install -r requirements.txt`
4. Start: `gunicorn job_portal.wsgi`
5. Add env vars (SECRET_KEY, DEBUG=False)

---
Built by [Your Name] | GitHub: [your-github]
