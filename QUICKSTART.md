# UtopiaHire - Quick Start Guide

Get UtopiaHire running locally in 5 minutes!

## ⚡ Quick Start (Development)

### 1. Frontend Setup (1 minute)

```bash
# Navigate to project root
cd /path/to/utopiahire

# Serve with Python (if installed)
python -m http.server 8000

# OR serve with Node.js
npx serve

# Access at: http://localhost:8000
```

That's it! The frontend works independently with demo data.

### 2. Backend Setup (4 minutes)

```bash
# Navigate to backend
cd backend

# Install dependencies
pip install -r requirements.txt

# Set up database (if PostgreSQL is installed)
createdb utopiahire

# Run migrations
python manage.py migrate

# Load sample data (optional)
python load_sample_data.py

# Create superuser (optional, for admin access)
python manage.py createsuperuser

# Start backend
python manage.py runserver

# Backend runs at: http://localhost:8000
```

### 3. Connect Frontend to Backend (1 minute)

Edit `api-config.js`:
```javascript
const API_CONFIG = {
  BASE_URL: 'http://localhost:8000',
  // ...
};
```

Uncomment API calls in:
- `job-matcher.html` (lines 86-96)

## 🎯 What You Get

### Working Features
✅ Home page with futuristic design
✅ Resume reviewer (demo mode)
✅ AI Interview coach (demo mode)
✅ Job matcher with search/filter
✅ About/vision page
✅ Responsive design
✅ Smooth animations

### With Backend Connected
✅ Real job data from database
✅ Submit applications to database
✅ Search jobs via API
✅ All CRUD operations

## 🔥 Common Commands

```bash
# Frontend
cd /path/to/utopiahire
python -m http.server 8000

# Backend
cd backend
pip install -r requirements.txt  # First time
python manage.py runserver       # Development mode
python manage.py migrate         # Apply migrations
python load_sample_data.py       # Load sample data

# Database
createdb utopiahire              # Create database
psql utopiahire                  # Open database
\dt                              # List tables
SELECT * FROM jobs_job;          # View jobs
```

## 📁 Project Structure

```
utopiahire/
├── index.html                 # Home page
├── resume-reviewer.html       # Resume analysis
├── ai-interviewer.html        # AI interviews
├── job-matcher.html          # Job search
├── about.html                 # About page
├── styles.css                 # All styles
├── script.js                  # Main JS
├── api-config.js             # API config
└── backend/                  # Backend API
    ├── server.js
    ├── routes/
    └── database/
```

## 🌐 Pages Overview

1. **Home** (`index.html`)
   - Hero section
   - Feature highlights
   - Call-to-action buttons

2. **Resume Reviewer** (`resume-reviewer.html`)
   - Upload resume
   - Get AI analysis
   - View improvements

3. **AI Interview** (`ai-interviewer.html`)
   - Practice interviews
   - Get feedback
   - See performance score

4. **Job Matcher** (`job-matcher.html`)
   - Browse jobs
   - Search & filter
   - View details (modal)

5. **About** (`about.html`)
   - Mission & vision
   - Team info
   - Technology stack

## 🎨 Design Features

- ✨ Neon/glassmorphism UI
- 🌈 Holographic effects
- 🎭 Smooth animations
- 📱 Fully responsive
- ⚡ Fast loading
- 🎯 Interactive components

## 🧪 Testing

### Test Frontend
1. Open http://localhost:8000
2. Navigate all pages
3. Try interactions:
   - Click buttons
   - Open modals
   - Use search/filters
   - Submit forms

### Test Backend
```bash
# Health check
curl http://localhost:8000/api/health

# Get jobs
curl http://localhost:8000/api/jobs/

# Search jobs
curl "http://localhost:8000/api/jobs/?search=developer"

# Submit application
curl -X POST http://localhost:8000/api/applications/ \
  -H "Content-Type: application/json" \
  -d '{"name":"John","email":"john@example.com","subject":"Test","message":"Hello"}'
```

## 🚀 Next Steps

1. ✅ Frontend works with demo data
2. ⏳ Set up PostgreSQL
3. ⏳ Connect to real API
4. ⏳ Deploy to production
5. ⏳ Add more features

## 📚 Documentation

- [README.md](./README.md) - Full documentation
- [DEPLOYMENT.md](./DEPLOYMENT.md) - Deployment guide
- [backend/README.md](./backend/README.md) - API docs

## 💡 Tips

### Frontend Only
- Works without backend
- All features in demo mode
- Perfect for showing design

### Full Stack
- Need PostgreSQL
- Connect to real database
- Production-ready

### Deployment
- Frontend: Vercel/Netlify
- Backend: Render/Railway
- Database: PostgreSQL

## 🆘 Troubleshooting

**Can't see styles?**
- Use a local server (don't open files directly)
- Python: `python -m http.server 8000`

**Backend won't start?**
- Check if PostgreSQL is running
- Verify database credentials in settings.py
- Run migrations: python manage.py migrate

**Database errors?**
- Run migrations: `python manage.py migrate`
- Check PostgreSQL is running
- Verify database credentials

**CORS errors?**
- Update `api-config.js` BASE_URL to http://localhost:8000
- Check backend CORS settings in settings.py
- Verify backend is running

## 🎉 You're Ready!

Your UtopiaHire platform is now running locally. 

Next: Deploy to production (see DEPLOYMENT.md)

Questions? Check the full README.md or open an issue.
