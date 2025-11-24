"""
Resume Review and Interview API Views
"""
import json
from rest_framework.decorators import api_view, APIView
from rest_framework.response import Response
from rest_framework import status
from .services import (
    extract_pdf_text, 
    review_resume, 
    generate_improved_resume,
    load_models
)
from .interview_service import question_generator

# Load models on startup (gracefully, won't crash if models missing)
try:
    load_models()
except Exception as e:
    print(f"Warning: Could not load models on startup: {e}")
    print("Resume review functionality will be limited until model files are added.")

class InterviewQuestionsView(APIView):
    """
    API endpoint to get interview questions
    
    Accepts:
    - position: Job position (e.g., "Software Engineer")
    - industry: Industry (e.g., "Technology")
    - difficulty: Difficulty level (junior, mid, senior, executive)
    - count: Number of questions to return (default: 5)
    
    Returns list of questions with categories
    """
    def post(self, request):
        try:
            # Get parameters from request data
            data = request.data if hasattr(request, 'data') else json.loads(request.body)
            
            position = data.get('position', '')
            industry = data.get('industry', '')
            difficulty = data.get('difficulty', 'mid')
            count = min(int(data.get('count', 5)), 20)  # Limit to 20 questions max
            
            # Get questions from generator
            questions = question_generator.get_questions(
                position=position,
                industry=industry,
                difficulty=difficulty,
                num_questions=count
            )
            
            return Response({
                'status': 'success',
                'questions': questions
            })
            
        except Exception as e:
            return Response({
                'status': 'error',
                'message': str(e)
            }, status=status.HTTP_400_BAD_REQUEST)


@api_view(['POST'])
def review_resume_api(request):
    """
    API endpoint to review a resume
    
    Accepts:
    - PDF file upload (multipart/form-data) with key 'file'
    - OR text content (application/json) with key 'resume_text'
    - Optional: intended_job (as form data or in JSON)
    
    Returns analysis with predicted job category and suggestions
    """
    resume_text = None
    intended_job_title = None
    
    # Print request data for debugging
    print("Request data:", request.data)
    print("Request FILES:", request.FILES)
    print("Content type:", request.content_type)
    
    # Handle file upload (multipart/form-data)
    if 'file' in request.FILES:
        uploaded_file = request.FILES['file']
        
        # Check file type
        if not uploaded_file.name.lower().endswith('.pdf'):
            return Response(
                {'error': 'Only PDF files are supported'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Extract text from PDF
        try:
            resume_text = extract_pdf_text(uploaded_file)
            if not resume_text or not resume_text.strip():
                return Response(
                    {'error': 'Could not extract text from PDF. The file might be empty, corrupted, or image-based. Try converting to text-based PDF or paste the text manually.'},
                    status=status.HTTP_400_BAD_REQUEST
                )
        except ValueError as e:
            # Specific error from extract_pdf_text
            return Response(
                {'error': str(e)},
                status=status.HTTP_400_BAD_REQUEST
            )
        except Exception as e:
            # General error
            import traceback
            print(f"PDF extraction error: {e}")
            print(traceback.format_exc())
            return Response(
                {'error': f'Error reading PDF: {str(e)}. Make sure the PDF is not password-protected or corrupted.'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        # Get intended_job from form data
        intended_job_title = request.data.get('intended_job', '').strip() or None
    
    # Handle text input (application/json or form-urlencoded)
    elif 'resume_text' in request.data:
        resume_text = request.data['resume_text']
        intended_job_title = request.data.get('intended_job', '').strip() or None
    
    else:
        return Response(
            {'error': 'No resume content provided. Please upload a PDF file or provide resume text.'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    if not resume_text or not resume_text.strip():
        return Response(
            {'error': 'Resume text is empty'},
            status=status.HTTP_400_BAD_REQUEST
        )
    
    # Review resume
    try:
        review_result = review_resume(resume_text, intended_job_title)
    except Exception as e:
        import traceback
        print(f"Error in review_resume: {e}")
        print(traceback.format_exc())
        return Response(
            {'error': f'Error analyzing resume: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    
    if 'error' in review_result:
        return Response(
            review_result,
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )
    
    # Use analysis from review_result if available (from basic_resume_analysis)
    if 'analysis' in review_result:
        analysis = review_result['analysis']
    else:
        # Generate improvement suggestions (for ML mode)
        suggestions = []
        if review_result.get('match') == False and intended_job_title:
            suggestions.append(f"Resume appears to be for '{review_result['predicted_job']}' but you're targeting '{intended_job_title}'. Consider tailoring your resume.")
        
        if review_result.get('keyword_overlap', 0) < 3:
            suggestions.append("Add more industry-specific keywords to improve ATS compatibility.")
        
        if review_result.get('confidence') == 'low':
            suggestions.append("Resume may need more relevant experience or skills for the target role.")
        
        analysis = {
            'strong_points': [
                f"Predicted job category: {review_result['predicted_job']}",
                f"Keyword alignment: {review_result.get('keyword_overlap', 0)} matching keywords"
            ],
            'improvements': suggestions
        }
    
    return Response({
        'predicted_job': review_result.get('predicted_job'),
        'intended_job': review_result.get('intended_job'),
        'match': review_result.get('match', False),
        'keyword_overlap': review_result.get('keyword_overlap', 0),
        'confidence': review_result.get('confidence', 'medium'),
        'suggestions': analysis.get('improvements', []),
        'analysis': analysis,
        'basic_mode': review_result.get('basic_mode', False)  # Flag if using basic analysis
    })


@api_view(['POST'])
def generate_resume_api(request):
    """
    API endpoint to generate/improve a resume
    
    Accepts:
    - PDF file upload OR resume_text
    - Optional: target_job_title
    
    Returns improved resume structure
    """
    resume_text = None
    target_job_title = None
    
    # Handle file upload
    if 'file' in request.FILES:
        uploaded_file = request.FILES['file']
        
        if not uploaded_file.name.lower().endswith('.pdf'):
            return Response(
                {'error': 'Only PDF files are supported'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        try:
            resume_text = extract_pdf_text(uploaded_file)
        except Exception as e:
            return Response(
                {'error': f'Error reading PDF: {str(e)}'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        target_job_title = request.data.get('target_job_title', '').strip() or None
    
    # Handle text input
    elif 'resume_text' in request.data:
        resume_text = request.data['resume_text']
        target_job_title = request.data.get('target_job_title', '').strip() or None
    
    else:
        # Can generate from job title alone
        target_job_title = request.data.get('target_job_title', '').strip()
        if not target_job_title:
            return Response(
                {'error': 'Please provide either a resume (file/text) or target_job_title'},
                status=status.HTTP_400_BAD_REQUEST
            )
    
    # Generate improved resume
    try:
        improved_resume = generate_improved_resume(resume_text or "", target_job_title)
        return Response(improved_resume)
    except Exception as e:
        return Response(
            {'error': f'Error generating resume: {str(e)}'},
            status=status.HTTP_500_INTERNAL_SERVER_ERROR
        )

