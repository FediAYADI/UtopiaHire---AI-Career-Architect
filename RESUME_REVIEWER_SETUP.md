# Resume Reviewer Setup Guide

## Overview

The Resume Reviewer/Rewriter feature has been integrated into your Django application. It uses your trained XGBoost model to analyze resumes and generate improved versions.

## Setup Steps

### 1. Install Dependencies

Install the required Python packages:

```bash
cd backend
pip install -r requirements.txt
```

This will install:
- PyPDF2 (PDF text extraction)
- nltk (Natural language processing)
- scikit-learn (ML utilities)
- xgboost (Trained model)
- numpy (Numerical operations)
- python-docx (Word document generation)

### 2. Add Model Files

From your Jupyter notebook, extract and save the trained model files to `backend/models/`:

**In your notebook, run:**
```python
import pickle

# Save the models
pickle.dump(xgb, open("xgb_model.pkl", "wb"))
pickle.dump(tfidf, open("tfidf.pkl", "wb"))
pickle.dump(le, open("label_encoder.pkl", "wb"))
pickle.dump(pdf_df, open("pdf_dataset.pkl", "wb"))
```

**Then copy these files to:**
```
backend/models/
  ├── xgb_model.pkl
  ├── tfidf.pkl
  ├── label_encoder.pkl
  └── pdf_dataset.pkl
```

### 3. Start the Server

```bash
cd backend
python manage.py runserver
```

### 4. Access the Resume Reviewer

Visit: http://localhost:8000/resume-reviewer.html

## API Endpoints

### Review Resume
**POST** `/api/resume/review/`

**With file upload:**
```javascript
const formData = new FormData();
formData.append('file', pdfFile);
formData.append('intended_job_title', 'Software Engineer'); // Optional

fetch('/api/resume/review/', {
    method: 'POST',
    body: formData
});
```

**With text:**
```javascript
fetch('/api/resume/review/', {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({
        resume_text: 'Resume text here...',
        intended_job_title: 'Software Engineer' // Optional
    })
});
```

**Response:**
```json
{
    "predicted_job": "Information Technology",
    "intended_job": "Software Engineer",
    "match": false,
    "keyword_overlap": 5,
    "confidence": "high",
    "suggestions": ["Add more industry-specific keywords..."],
    "analysis": {
        "strong_points": ["..."],
        "improvements": ["..."]
    }
}
```

### Generate Improved Resume
**POST** `/api/resume/generate/`

**With file upload:**
```javascript
const formData = new FormData();
formData.append('file', pdfFile);
formData.append('target_job_title', 'Software Engineer'); // Optional

fetch('/api/resume/generate/', {
    method: 'POST',
    body: formData
});
```

**Response:**
```json
{
    "name": "John Doe",
    "email": "john@example.com",
    "phone": "+1234567890",
    "summary": "Software Engineer with 5 years of experience...",
    "skills": ["Python", "JavaScript", "Django", ...],
    "predicted_job": "Information Technology"
}
```

## Features

✅ **Resume Analysis**
- Predicts job category from resume content
- Compares against target job title
- Identifies keyword gaps
- Provides improvement suggestions

✅ **Resume Generation**
- Generates improved professional summary
- Extracts and optimizes skills list
- Tailors content to target job category
- Maintains contact information

✅ **File Support**
- PDF upload support
- Text paste option
- Automatic text extraction

## Troubleshooting

### Models Not Loading
If you see "Models not loaded" errors:
1. Check that `.pkl` files are in `backend/models/`
2. Ensure files are not corrupted
3. Check Django server logs for detailed errors

### PDF Extraction Errors
- Ensure PDF is not password protected
- Check PDF is not corrupted
- Try a different PDF file

### API Errors
- Check Django server is running
- Verify URL endpoints are correct (`/api/resume/review/` and `/api/resume/generate/`)
- Check browser console for CORS or network errors

## Next Steps

1. **Test the API** using the Resume Reviewer page
2. **Upload model files** from your notebook
3. **Customize suggestions** by modifying `backend/resume_reviewer/services.py`
4. **Add more features** like resume download in DOCX format

## Model Training Notes

The model was trained on:
- 24 job categories
- 2,484 resumes
- TF-IDF vectorization with unigrams + bigrams
- XGBoost classifier
- Accuracy: ~78%

Job categories include:
- INFORMATION-TECHNOLOGY
- BUSINESS-DEVELOPMENT
- FINANCE
- ENGINEERING
- ACCOUNTANT
- And 19 more categories...

