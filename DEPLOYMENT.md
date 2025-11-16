# UtopiaHire Deployment Guide

Complete guide to deploying UtopiaHire frontend and backend.

## 📋 Overview

UtopiaHire consists of two parts:
- **Frontend**: Static HTML/CSS/JS site (in root directory)
- **Backend**: Node.js + Express API (in `backend/` directory)

## 🚀 Frontend Deployment

### Option 1: Vercel (Recommended)

1. **Install Vercel CLI**
```bash
npm install -g vercel
```

2. **Deploy**
```bash
vercel
```

3. **Production Deploy**
```bash
vercel --prod
```

### Option 2: Netlify

1. **Via Dashboard**
   - Go to [netlify.com](https://netlify.com)
   - Drag and drop the entire project folder
   - Or connect your GitHub repository

2. **Via CLI**
```bash
npm install -g netlify-cli
netlify deploy
netlify deploy --prod
```

### Option 3: GitHub Pages

1. Create a GitHub repository
2. Push your code
3. Go to Settings → Pages
4. Select source branch: `main`
5. Your site will be at: `username.github.io/repo-name`

## 🔧 Backend Deployment

### Option 1: Render (Recommended)

1. **Create PostgreSQL Database**
   - Go to [render.com](https://render.com)
   - Click "New +" → "PostgreSQL"
   - Name: `utopiahire-db`
   - Region: Choose closest
   - Create database

2. **Deploy Backend**
   - Click "New +" → "Web Service"
   - Connect GitHub repository
   - Root Directory: `backend`
   - Environment: `Python 3`
   - Build Command: `pip install -r requirements.txt && python manage.py migrate`
   - Start Command: `gunicorn utopiahire.wsgi:application`
   - **Environment Variables:**
     ```
     DATABASE_URL=<from-postgres-info>
     DJANGO_SECRET_KEY=<generate-new-secret-key>
     DJANGO_ALLOWED_HOSTS=<your-domain>
     PYTHON_VERSION=3.12
     ```

3. **Get Backend URL**
   - Your API will be at: `https://your-app.onrender.com`

### Option 2: Railway

1. **Create Project**
   - Go to [railway.app](https://railway.app)
   - Click "New Project"
   - Select "Deploy from GitHub"

2. **Add PostgreSQL**
   - Click "+ New"
   - Select "Database" → "Add PostgreSQL"
   - Copy connection string

3. **Deploy Backend**
   - Select repository
   - Root Directory: `backend`
   - Start Command: `python manage.py migrate && gunicorn utopiahire.wsgi:application`
   - Environment Variables:
     ```
     DATABASE_URL=<from-postgres>
     DJANGO_SECRET_KEY=<generate-new-secret-key>
     DJANGO_ALLOWED_HOSTS=<your-domain>
     ```

### Option 3: Heroku

1. **Create App**
   - Go to [heroku.com](https://heroku.com)
   - Create new app
   - Add PostgreSQL addon
   - Connect GitHub repository

2. **Deploy**
   - Add `Procfile` with: `web: gunicorn utopiahire.wsgi:application`
   - Add `runtime.txt` with: `python-3.12.x`
   - Deploy from GitHub
   - Run migrations: `heroku run python manage.py migrate`

### Option 4: DigitalOcean App Platform

1. **Create App**
   - Connect GitHub
   - Select repository
   - Root Directory: `backend`
   - Build command: `pip install -r requirements.txt`
   - Run command: `python manage.py migrate && gunicorn utopiahire.wsgi:application`

2. **Add Database**
   - Components → Add Database
   - Select PostgreSQL
   - Add environment variables

## 🔗 Connect Frontend to Backend

After deploying backend, update `api-config.js`:

```javascript
const API_CONFIG = {
  // Update this with your deployed backend URL
  BASE_URL: 'https://your-backend.onrender.com',
  // ...
};
```

Then uncomment the API calls in:
- `job-matcher.html` (line 86-96)

## ✅ Post-Deployment Checklist

### Frontend
- [ ] Update `api-config.js` with backend URL
- [ ] Test all pages load correctly
- [ ] Test navigation works
- [ ] Test responsive design on mobile
- [ ] Check console for errors

### Backend
- [ ] Database migrations applied
- [ ] Sample data loaded (optional)
- [ ] Health endpoint working: `/api/health`
- [ ] Jobs endpoint working: `/api/jobs/`
- [ ] Applications endpoint working: `/api/applications/`
- [ ] CORS configured correctly
- [ ] Django admin accessible at `/admin/`

### Integration
- [ ] Job matcher loads jobs from API
- [ ] No CORS errors in console
- [ ] Error handling works

## 🧪 Testing Production

### Test Health Check
```bash
curl https://your-backend.onrender.com/api/health
```

### Test Jobs Endpoint
```bash
curl https://your-backend.onrender.com/api/jobs/
```

### Test Application Submission
```bash
curl -X POST https://your-backend.onrender.com/api/applications/ \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Test User",
    "email": "test@example.com",
    "subject": "Test",
    "message": "This is a test message"
  }'
```

## 🔒 Security Checklist

- [ ] Backend has CORS configured
- [ ] Security middleware enabled (Django default)
- [ ] Input validation on all endpoints (Django REST Framework serializers)
- [ ] Database credentials in environment variables (not in code)
- [ ] HTTPS enabled (automatically on Render/Railway/Heroku)
- [ ] No sensitive data in frontend code
- [ ] SECRET_KEY in environment variables
- [ ] DEBUG set to False in production

## 📊 Monitoring

### Health Checks
- Set up uptime monitoring (UptimeRobot, Pingdom)
- Monitor `/api/health` endpoint

### Logs
- Check Render/Railway logs for errors
- Monitor database connection issues

### Database
- Set up automated backups
- Monitor database size
- Check for slow queries

## 🐛 Troubleshooting

### Frontend Can't Connect to Backend

**Issue**: CORS errors in console
**Solution**: 
1. Check backend CORS configuration
2. Update `api-config.js` BASE_URL
3. Verify backend is running

**Issue**: 404 errors
**Solution**: 
1. Check backend URL is correct
2. Verify backend routes exist
3. Check browser network tab

### Backend Issues

**Issue**: Database connection error
**Solution**:
1. Verify environment variables
2. Check database is running
3. Test connection with `psql`

**Issue**: Port already in use
**Solution**:
1. Use process environment variable: `PORT=${{PORT}}`
2. Don't hardcode port numbers

## 📈 Scaling

### When Traffic Grows

1. **Database**
   - Enable connection pooling (already in code)
   - Add read replicas
   - Implement caching (Redis)

2. **Backend**
   - Add load balancing
   - Use CDN for static assets
   - Implement rate limiting

3. **Frontend**
   - Add caching headers
   - Use CDN for assets
   - Optimize images and scripts

## 📞 Support

If you encounter issues:
1. Check logs in deployment platform
2. Test endpoints with curl
3. Review environment variables
4. Check database connectivity

For more help, see [README.md](./README.md) or create an issue on GitHub.
