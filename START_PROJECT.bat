@echo off
echo ========================================
echo UtopiaHire - Unified Server
echo ========================================
echo.
echo Starting Django server (Frontend + Backend) on port 8000...
echo.
echo Your website will be available at: http://localhost:8000
echo API endpoints: http://localhost:8000/api/
echo.
echo Press Ctrl+C to stop the server.
echo.

cd backend
python manage.py runserver

echo.
echo Server stopped.
pause
