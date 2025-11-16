# Fixing Server Errors

## Common Errors and Solutions

### 1. Missing Python Packages

**Error:** `ModuleNotFoundError: No module named 'numpy'` (or pandas, nltk, etc.)

**Solution:**
```bash
cd backend
pip install -r requirements.txt
```

This will install all required packages:
- numpy
- pandas
- PyPDF2
- nltk
- scikit-learn
- xgboost
- python-docx

### 2. NLTK Stopwords Not Downloaded

**Error:** `LookupError: resource 'stopwords' not found`

**Solution:**
The code should auto-download, but if it doesn't:
```python
import nltk
nltk.download('stopwords')
```

### 3. Model Files Not Found

**Error:** `Models not loaded` or warnings about missing .pkl files

**Solution:**
- This is expected if you haven't added model files yet
- The server will still run, but resume review won't work
- To fix: Copy your `.pkl` files to `backend/models/` directory

### 4. Import Errors at Startup

**Error:** Import errors when Django starts

**Solution:**
1. Check Python version (needs 3.8+)
2. Install all dependencies:
   ```bash
   pip install -r backend/requirements.txt
   ```
3. If using virtual environment, make sure it's activated

### 5. Django App Not Registered

**Error:** `ModuleNotFoundError: No module named 'resume_reviewer'`

**Solution:**
- Check that `resume_reviewer` is in `INSTALLED_APPS` in `backend/utopiahire/settings.py`
- This should already be fixed, but verify if you see this error

## Testing Your Setup

### Step 1: Test Imports
```bash
cd backend
python test_imports.py
```

This will check if all Python packages are installed correctly.

### Step 2: Test Django Setup
```bash
cd backend
python manage.py check
```

This will verify your Django configuration.

### Step 3: Try Starting Server
```bash
cd backend
python manage.py runserver
```

You should see:
- No import errors
- Django starting message
- Possibly warnings about missing model files (this is OK)

## Quick Fix Checklist

- [ ] All packages installed: `pip install -r backend/requirements.txt`
- [ ] Virtual environment activated (if using one)
- [ ] Django app registered in settings.py
- [ ] Model files in `backend/models/` (optional but recommended)
- [ ] No syntax errors in Python files

## Still Having Issues?

1. **Check the exact error message** - share it and I can help fix it
2. **Check Python version**: `python --version` (should be 3.8+)
3. **Check Django installation**: `python -c "import django; print(django.get_version())"`
4. **Run the test script**: `python backend/test_imports.py`

## Notes

- The server should start even without model files
- Resume review API will return errors if models aren't loaded
- All other features (jobs, applications, auth) will work normally
- Model files are only needed for the resume reviewer feature

