"""
Resume Review ML Service
Handles loading and using the trained model for resume analysis
"""
import re
import pickle
from pathlib import Path

# Optional imports - gracefully handle if packages not installed
try:
    import numpy as np
    NUMPY_AVAILABLE = True
except ImportError:
    NUMPY_AVAILABLE = False
    print("Warning: numpy not installed. Install with: pip install numpy")

try:
    import pandas as pd
    PANDAS_AVAILABLE = True
except ImportError:
    PANDAS_AVAILABLE = False
    print("Warning: pandas not installed. Install with: pip install pandas")

try:
    import PyPDF2
    PYPDF2_AVAILABLE = True
except ImportError:
    PYPDF2_AVAILABLE = False
    print("Warning: PyPDF2 not installed. Install with: pip install PyPDF2")

try:
    import nltk
    from nltk.corpus import stopwords
    NLTK_AVAILABLE = True
    # Download NLTK data if not available
    try:
        nltk.data.find('corpora/stopwords')
        stop_words = set(stopwords.words('english'))
    except LookupError:
        try:
            nltk.download('stopwords', quiet=True)
            stop_words = set(stopwords.words('english'))
        except Exception as e:
            print(f"Warning: Could not load NLTK stopwords: {e}")
            stop_words = set()  # Fallback to empty set
except ImportError:
    NLTK_AVAILABLE = False
    stop_words = set()
    print("Warning: nltk not installed. Install with: pip install nltk")

try:
    from sklearn.feature_extraction.text import TfidfVectorizer
    SKLEARN_AVAILABLE = True
except ImportError:
    SKLEARN_AVAILABLE = False
    print("Warning: scikit-learn not installed. Install with: pip install scikit-learn")

try:
    from xgboost import XGBClassifier
    XGBOOST_AVAILABLE = True
except ImportError:
    XGBOOST_AVAILABLE = False
    print("Warning: xgboost not installed. Install with: pip install xgboost")


# Model file paths (will be stored in backend/models directory)
BASE_DIR = Path(__file__).resolve().parent.parent
MODEL_DIR = BASE_DIR / 'models'
MODEL_DIR.mkdir(exist_ok=True)

MODEL_FILES = {
    'xgb': MODEL_DIR / 'xgb_model.pkl',
    'tfidf': MODEL_DIR / 'tfidf.pkl',
    'label_encoder': MODEL_DIR / 'label_encoder.pkl',
    'dataset': MODEL_DIR / 'pdf_dataset.pkl'
}

# Global model variables (loaded once on startup)
xgb_model = None
tfidf_vectorizer = None
label_encoder = None
pdf_dataset = None


def load_models():
    """Load trained models into memory"""
    global xgb_model, tfidf_vectorizer, label_encoder, pdf_dataset
    
    if xgb_model is not None:
        return  # Already loaded
    
    loaded_count = 0
    
    try:
        # Load models if they exist
        if MODEL_FILES['xgb'].exists():
            import xgboost as xgb
            import warnings
            from xgboost import XGBClassifier
            
            # Suppress the XGBoost version warning
            with warnings.catch_warnings():
                warnings.filterwarnings('ignore', category=UserWarning)
                try:
                    # Try loading with scikit-learn API first
                    xgb_model = XGBClassifier()
                    xgb_model.load_model(MODEL_FILES['xgb'])
                    loaded_count += 1
                    print("✓ Loaded XGBoost model using scikit-learn API")
                except Exception as e:
                    print(f"Warning: Could not load XGBoost model with scikit-learn API: {e}")
                    try:
                        # Try loading with pickle
                        with open(MODEL_FILES['xgb'], 'rb') as f:
                            xgb_model = pickle.load(f)
                        loaded_count += 1
                        print("✓ Loaded XGBoost model using pickle")
                    except Exception as e:
                        print(f"Error loading XGBoost model: {e}")
                        xgb_model = None
        else:
            print(f"Model file not found: {MODEL_FILES['xgb']}")
        
        if MODEL_FILES['tfidf'].exists():
            with open(MODEL_FILES['tfidf'], 'rb') as f:
                tfidf_vectorizer = pickle.load(f)
            loaded_count += 1
        else:
            print(f"Model file not found: {MODEL_FILES['tfidf']}")
        
        if MODEL_FILES['label_encoder'].exists():
            with open(MODEL_FILES['label_encoder'], 'rb') as f:
                label_encoder = pickle.load(f)
            loaded_count += 1
        else:
            print(f"Model file not found: {MODEL_FILES['label_encoder']}")
        
        if MODEL_FILES['dataset'].exists():
            with open(MODEL_FILES['dataset'], 'rb') as f:
                pdf_dataset = pickle.load(f)
            loaded_count += 1
        else:
            print(f"Dataset file not found: {MODEL_FILES['dataset']} (optional but recommended)")
                
        if loaded_count >= 3:
            print("✓ Resume review models loaded successfully")
        else:
            print(f"⚠ Only {loaded_count}/3 core model files found. Resume review may be limited.")
            print("  Place model files (.pkl) in: backend/models/")
    except Exception as e:
        print(f"✗ Error loading models: {e}")
        print("  Please ensure model files are in backend/models/ directory")
        import traceback
        traceback.print_exc()


def clean_text(text):
    """Clean and preprocess text for ML model"""
    if not isinstance(text, str):
        return ""
    text = text.lower()
    text = re.sub(r'\d+', ' ', text)
    text = re.sub(r'[^\w\s]', ' ', text)
    text = re.sub(r'\s+', ' ', text).strip()
    if stop_words:
        text = ' '.join([w for w in text.split() if w not in stop_words])
    return text


def extract_pdf_text(file):
    """Extract text from uploaded PDF file"""
    if not PYPDF2_AVAILABLE:
        raise ValueError("PyPDF2 is not installed. Install with: pip install PyPDF2")
    
    try:
        # Reset file pointer to beginning if needed
        if hasattr(file, 'seek'):
            file.seek(0)
        
        reader = PyPDF2.PdfReader(file)
        
        # Check if PDF is encrypted
        if reader.is_encrypted:
            raise ValueError("PDF is password-protected. Please remove the password or use an unlocked version.")
        
        text = ""
        num_pages = len(reader.pages)
        
        if num_pages == 0:
            raise ValueError("PDF appears to be empty or corrupted.")
        
        for i, page in enumerate(reader.pages):
            try:
                page_text = page.extract_text()
                if page_text and page_text.strip():
                    text += page_text + "\n"
            except Exception as e:
                print(f"Warning: Could not extract text from page {i+1}: {e}")
                continue
        
        if not text or not text.strip():
            raise ValueError("Could not extract any text from PDF. The PDF might be image-based (scanned). Try using OCR or paste the text manually.")
        
        return text.strip()
        
    except ValueError:
        # Re-raise ValueError as-is (these are user-friendly messages)
        raise
    except Exception as e:
        raise ValueError(f"Error reading PDF: {str(e)}. The file might be corrupted or in an unsupported format.")


def basic_resume_analysis(resume_text, intended_job_title=None):
    """
    Basic resume analysis without ML models
    Provides simple keyword-based suggestions
    """
    cleaned_text = clean_text(resume_text)
    
    # Basic keyword analysis
    resume_lower = resume_text.lower()
    
    # Check for common sections
    has_summary = any(word in resume_lower for word in ['summary', 'objective', 'profile', 'about'])
    has_experience = any(word in resume_lower for word in ['experience', 'employment', 'work history', 'professional'])
    has_education = any(word in resume_lower for word in ['education', 'degree', 'university', 'college'])
    has_skills = any(word in resume_lower for word in ['skills', 'technical', 'competencies', 'abilities'])
    
    # Count action verbs
    action_verbs = ['led', 'managed', 'developed', 'designed', 'implemented', 'improved', 
                   'increased', 'reduced', 'created', 'launched', 'achieved', 'delivered',
                   'optimized', 'built', 'analyzed', 'coordinated', 'executed']
    verb_count = sum(1 for verb in action_verbs if verb in resume_lower)
    
    # Check for quantifiable achievements (numbers)
    has_numbers = bool(re.search(r'\d+', resume_text))
    
    # Basic suggestions
    suggestions = []
    strong_points = []
    
    if has_summary:
        strong_points.append("Professional summary present")
    else:
        suggestions.append("Consider adding a professional summary section")
    
    if has_experience:
        strong_points.append("Work experience section included")
    else:
        suggestions.append("Add a work experience section")
    
    if verb_count > 3:
        strong_points.append(f"Good use of action verbs ({verb_count} found)")
    else:
        suggestions.append("Use more action verbs to describe achievements")
    
    if has_numbers:
        strong_points.append("Quantifiable achievements found")
    else:
        suggestions.append("Add specific metrics and numbers to quantify achievements")
    
    if has_education:
        strong_points.append("Education section included")
    else:
        suggestions.append("Include your education credentials")
    
    if has_skills:
        strong_points.append("Skills section present")
    else:
        suggestions.append("Add a dedicated skills section")
    
    # Word count check
    word_count = len(resume_text.split())
    if word_count < 200:
        suggestions.append(f"Resume is quite short ({word_count} words). Consider expanding with more details.")
    elif word_count > 1000:
        suggestions.append(f"Resume is very long ({word_count} words). Consider condensing to 1-2 pages.")
    else:
        strong_points.append(f"Appropriate length ({word_count} words)")
    
    return {
        "predicted_job": intended_job_title or "General Professional",
        "intended_job": intended_job_title,
        "match": True,  # Can't verify without models
        "keyword_overlap": verb_count,
        "confidence": "medium",
        "analysis": {
            "strong_points": strong_points,
            "improvements": suggestions
        },
        "basic_mode": True  # Flag to indicate basic analysis
    }


def review_resume(resume_text, intended_job_title=None):
    """
    Review a resume and predict job category
    
    Args:
        resume_text: Raw text from resume
        intended_job_title: Optional intended job title to compare against
    
    Returns:
        dict with predicted job, match status, and analysis
    """
    # Debug info
    print("\n=== Starting Resume Review ===")
    print(f"Resume length: {len(resume_text)} characters")
    print(f"Intended job: {intended_job_title}")
    
    # Validate input
    if not resume_text or not isinstance(resume_text, str):
        return {
            "error": "Resume text is empty or invalid",
            "predicted_job": None,
            "match": False,
            "model_used": "none"
        }
    
    if len(resume_text.strip()) < 50:
        return {
            "error": "Resume text is too short. Please provide at least 50 characters of resume content.",
            "predicted_job": None,
            "match": False,
            "model_used": "none"
        }
    
    # Check if required packages are available
    if not NUMPY_AVAILABLE or not SKLEARN_AVAILABLE or not XGBOOST_AVAILABLE:
        print("Warning: Required ML packages not available. Falling back to basic analysis.")
        result = basic_resume_analysis(resume_text, intended_job_title)
        result["model_used"] = "basic"
        return result
    
    # Load models if not already loaded
    if xgb_model is None or tfidf_vectorizer is None or label_encoder is None:
        print("Loading models...")
        load_models()
        
    # Check if models loaded successfully
    if xgb_model is None or tfidf_vectorizer is None or label_encoder is None:
        print("Warning: Could not load ML models. Falling back to basic analysis.")
        result = basic_resume_analysis(resume_text, intended_job_title)
        result["model_used"] = "basic"
        return result
    
    print("ML models loaded successfully")
    print(f"XGBoost model type: {type(xgb_model)}")
    print(f"TF-IDF vectorizer type: {type(tfidf_vectorizer)}")
    print(f"Label encoder type: {type(label_encoder)}")
    
    # Clean text
    cleaned_text = clean_text(resume_text)
    
    if not cleaned_text.strip():
        return {
            "error": "Could not extract meaningful text from resume",
            "predicted_job": None,
            "match": False
        }
    
    # Transform using TF-IDF
    try:
        print("Transforming text with TF-IDF...")
        X_tfidf = tfidf_vectorizer.transform([cleaned_text])
        print(f"TF-IDF shape: {X_tfidf.shape}")
    except Exception as e:
        print(f"Error in TF-IDF transformation: {str(e)}")
        return {
            "error": f"Error processing text: {str(e)}",
            "predicted_job": None,
            "match": False,
            "model_used": "error"
        }
    
    # Predict job category
    try:
        print("Making prediction with XGBoost model...")
        # Convert to DMatrix if using XGBoost's native interface
        import xgboost as xgb
        if hasattr(xgb_model, 'predict_proba'):
            # Scikit-learn API
            pred_label = xgb_model.predict(X_tfidf)[0]
        else:
            # Native XGBoost API
            dmatrix = xgb.DMatrix(X_tfidf)
            pred_label = int(xgb_model.predict(dmatrix)[0])
        
        print(f"Raw prediction: {pred_label}")
        
        # Handle label encoding
        if hasattr(label_encoder, 'classes_'):
            # Scikit-learn LabelEncoder
            predicted_job = label_encoder.inverse_transform([pred_label])[0]
        else:
            # Custom or different label encoder
            try:
                predicted_job = label_encoder[pred_label]
            except (KeyError, TypeError):
                # If direct lookup fails, try to find the label in the encoder
                if hasattr(label_encoder, 'classes_'):
                    predicted_job = label_encoder.classes_[pred_label]
                else:
                    predicted_job = f"Job_{pred_label}"  # Fallback
        
        print(f"Predicted job: {predicted_job}")
    except Exception as e:
        return {
            "error": f"Error predicting job category: {str(e)}",
            "predicted_job": None,
            "match": False
        }
    
    # Evaluate alignment if intended job provided
    match = False
    if intended_job_title:
        # Normalize for comparison
        predicted_normalized = predicted_job.lower().replace('-', ' ').replace('_', ' ')
        intended_normalized = intended_job_title.lower().strip()
        match = (predicted_normalized == intended_normalized or 
                 predicted_normalized in intended_normalized or 
                 intended_normalized in predicted_normalized)
    
    # Calculate keyword overlap
    keyword_overlap = 0
    if pdf_dataset is not None and hasattr(pdf_dataset, '__getitem__'):
        try:
            job_label = label_encoder.transform([predicted_job])[0]
            job_texts = pdf_dataset[pdf_dataset["Category_Label"] == job_label]["Clean_Text"]
            
            if len(job_texts) > 0:
                # Convert to list if pandas Series
                if hasattr(job_texts, 'tolist'):
                    job_texts = job_texts.tolist()
                
                # Get top keywords for this job category
                job_tfidf = tfidf_vectorizer.transform(job_texts)
                mean_tfidf = np.array(job_tfidf.mean(axis=0)).ravel()
                top_indices = mean_tfidf.argsort()[-20:][::-1]
                top_keywords = set([tfidf_vectorizer.get_feature_names_out()[i] for i in top_indices])
                
                resume_words = set(cleaned_text.split())
                keyword_overlap = len(top_keywords.intersection(resume_words))
        except Exception as e:
            print(f"Error calculating keyword overlap: {e}")
    
    return {
        "predicted_job": predicted_job.replace('-', ' ').title(),
        "intended_job": intended_job_title,
        "match": match,
        "keyword_overlap": keyword_overlap,
        "confidence": "high" if keyword_overlap > 5 else "medium" if keyword_overlap > 2 else "low"
    }


def get_top_keywords_for_job(job_title, top_n=20):
    """Get top keywords for a specific job category"""
    if not NUMPY_AVAILABLE or not PANDAS_AVAILABLE or not SKLEARN_AVAILABLE:
        return []
    
    if xgb_model is None or tfidf_vectorizer is None or label_encoder is None or pdf_dataset is None:
        load_models()
        if pdf_dataset is None or not hasattr(pdf_dataset, '__getitem__'):
            return []
    
    try:
        # Find job label - handle job title normalization
        job_title_upper = job_title.upper().replace(' ', '-')
        try:
            job_label = label_encoder.transform([job_title_upper])[0]
        except (ValueError, KeyError):
            # Try without transformation
            try:
                job_label = label_encoder.transform([job_title.upper()])[0]
            except (ValueError, KeyError):
                # Job title not in training data, return empty
                return []
        
        texts = pdf_dataset[pdf_dataset["Category_Label"] == job_label]["Clean_Text"]
        
        if len(texts) == 0:
            return []
        
        # Convert to list if pandas Series
        if hasattr(texts, 'tolist'):
            texts = texts.tolist()
        
        # Calculate TF-IDF for all texts in this category
        tfidf_matrix = tfidf_vectorizer.transform(texts)
        mean_tfidf = np.array(tfidf_matrix.mean(axis=0)).ravel()
        top_indices = mean_tfidf.argsort()[-top_n:][::-1]
        
        return [tfidf_vectorizer.get_feature_names_out()[i] for i in top_indices]
    except Exception as e:
        print(f"Error getting keywords: {e}")
        return []


def generate_basic_resume(resume_text, job_title=None):
    """Generate basic improved resume without ML models"""
    # Extract contact info
    email_re = re.compile(r'[\w\.-]+@[\w\.-]+\.\w+')
    phone_re = re.compile(r'(\+?\d{1,3}[\s-]?)?(\(?\d{2,4}\)?[\s-]?)?[\d\s-]{5,15}')
    
    email = email_re.search(resume_text)
    phone = phone_re.search(resume_text)
    
    # Extract name (first line that looks like a name)
    lines = [l.strip() for l in resume_text.splitlines() if l.strip()]
    name = "[Your Name]"
    if lines:
        first_line = lines[0]
        if 1 <= len(first_line.split()) <= 4 and len(first_line) < 40:
            name = first_line
    
    # Basic skills extraction
    skills_keywords = ['python', 'java', 'javascript', 'sql', 'html', 'css', 'react', 
                      'django', 'flask', 'node', 'aws', 'docker', 'git', 'linux',
                      'excel', 'powerpoint', 'management', 'leadership', 'communication',
                      'project', 'agile', 'scrum', 'analysis', 'design', 'development']
    
    found_skills = []
    resume_lower = resume_text.lower()
    for skill in skills_keywords:
        if skill in resume_lower:
            found_skills.append(skill.title())
    
    # If no skills found, add generic ones
    if not found_skills:
        found_skills = ["Teamwork", "Communication", "Leadership", "Problem Solving", "Project Management"]
    
    # Create basic summary
    years_match = re.search(r'(\d{1,2})\s*\+?\s*(years|yrs)\b', resume_text.lower())
    years = int(years_match.group(1)) if years_match else None
    
    job_display = (job_title.title() if job_title else "Professional")
    years_str = f"{years} years of " if years else ""
    
    summary = (
        f"{job_display} with {years_str}experience in {', '.join(found_skills[:3])}. "
        f"Proven track record delivering results and working collaboratively. "
        "Strong communicator and team player focused on measurable outcomes."
    )
    
    return {
        "name": name,
        "email": email.group(0) if email else "",
        "phone": phone.group(0).strip() if phone else "",
        "summary": summary,
        "skills": found_skills[:12] if len(found_skills) > 12 else found_skills,
        "predicted_job": job_title or "General Professional"
    }


def generate_improved_resume(resume_text, job_title=None):
    """
    Generate an improved resume based on job category
    
    Returns a structured resume dictionary
    """
    # If models aren't available, use basic generation
    if not NUMPY_AVAILABLE or not SKLEARN_AVAILABLE or not XGBOOST_AVAILABLE:
        return generate_basic_resume(resume_text, job_title)
    
    if xgb_model is None:
        load_models()
        if xgb_model is None:
            # Fall back to basic generation
            return generate_basic_resume(resume_text, job_title)
    
    # Extract contact info
    email_re = re.compile(r'[\w\.-]+@[\w\.-]+\.\w+')
    phone_re = re.compile(r'(\+?\d{1,3}[\s-]?)?(\(?\d{2,4}\)?[\s-]?)?[\d\s-]{5,15}')
    
    email = email_re.search(resume_text)
    phone = phone_re.search(resume_text)
    
    # Get predicted job if not provided
    if not job_title:
        review_result = review_resume(resume_text)
        if review_result.get('predicted_job') and not review_result.get('basic_mode'):
            job_title = review_result['predicted_job']
        else:
            job_title = "Professional"
    
    # Normalize job title for lookup
    job_title_normalized = job_title.upper().replace(' ', '-')
    
    # Get top keywords
    top_keywords = get_top_keywords_for_job(job_title_normalized, top_n=25)
    if not top_keywords:
        top_keywords = ["teamwork", "communication", "leadership", "project management", "problem solving"]
    
    # Create improved summary
    cleaned_text = clean_text(resume_text)
    years_match = re.search(r'(\d{1,2})\s*\+?\s*(years|yrs)\b', resume_text.lower())
    years = int(years_match.group(1)) if years_match else None
    
    core_skills = top_keywords[:5]
    years_str = f"{years} years of " if years else ""
    summary = (
        f"{job_title.title()} with {years_str}experience in {', '.join(core_skills)}. "
        f"Proven track record delivering results using {', '.join(core_skills[:3])}. "
        "Strong communicator and team player focused on measurable outcomes."
    )
    
    # Extract name (first line that looks like a name)
    lines = [l.strip() for l in resume_text.splitlines() if l.strip()]
    name = "[Your Name]"
    if lines:
        first_line = lines[0]
        if 1 <= len(first_line.split()) <= 4 and len(first_line) < 40:
            name = first_line
    
    # Create resume structure
    resume_data = {
        "name": name,
        "email": email.group(0) if email else "",
        "phone": phone.group(0).strip() if phone else "",
        "summary": summary,
        "skills": top_keywords[:12],
        "predicted_job": job_title
    }
    
    return resume_data
