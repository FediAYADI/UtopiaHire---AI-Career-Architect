# 🚀 Unified Server Setup

Your project now runs **both frontend and backend on a single Django server**!

## Quick Start

**Just run one command:**

### Windows:
```bash
START_PROJECT.bat
```

or

```bash
run.bat
```

### Manual:
```bash
cd backend
python manage.py runserver
```

## Access Your Application

- **Website**: http://localhost:8000
- **API Endpoints**: http://localhost:8000/api/
- **Admin Panel**: http://localhost:8000/admin/

## Available Pages

All pages are now accessible on port 8000:

- Home: http://localhost:8000/ or http://localhost:8000/index.html
- Job Matcher: http://localhost:8000/job-matcher.html
- Resume Reviewer: http://localhost:8000/resume-reviewer.html
- AI Interviewer: http://localhost:8000/ai-interviewer.html
- About: http://localhost:8000/about.html
- Sign In: http://localhost:8000/signin.html
- Sign Up: http://localhost:8000/signup.html

## What Changed?

1. ✅ Django now serves HTML files from the project root
2. ✅ Static files (CSS, JS) are served from Django
3. ✅ API configuration updated to use relative URLs (same server)
4. ✅ No more separate frontend server needed!

## Benefits

- **One command** to start everything
- **No CORS issues** (frontend and backend on same origin)
- **Simpler development** workflow
- **Easier deployment** (single server)

## Stopping the Server

Press `Ctrl+C` in the terminal window running the server.

