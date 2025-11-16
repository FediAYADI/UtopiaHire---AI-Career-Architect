"""
Views for serving frontend HTML files and API root
"""
from pathlib import Path
from django.http import HttpResponse, FileResponse
from django.views.decorators.csrf import csrf_exempt

# Get the project root directory (parent of backend)
PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent


def serve_frontend_file(request, file_path=''):
    """
    Serve HTML and other frontend files from the project root directory.
    This allows Django to serve the static HTML files.
    """
    # Default to index.html if no file specified
    if not file_path or file_path == '/':
        file_path = 'index.html'
    
    # Remove leading slash if present
    file_path = file_path.lstrip('/')
    
    # Construct full file path
    # Handle subdirectories like css/file.css, js/auth.js
    if file_path.startswith('css/') or file_path.startswith('js/'):
        # Already has subdirectory
        full_path = PROJECT_ROOT / file_path
    else:
        # Try root first
        full_path = PROJECT_ROOT / file_path
        # If not found and has no slash, try subdirectories
        if '/' not in file_path and not full_path.exists():
            # Try common subdirectories
            for subdir in ['css', 'js']:
                subdir_path = PROJECT_ROOT / subdir / file_path
                if subdir_path.exists():
                    full_path = subdir_path
                    break
    
    # Security: Ensure the file is within the project root
    try:
        full_path.resolve().relative_to(PROJECT_ROOT.resolve())
    except ValueError:
        # Path outside project root - deny access
        return HttpResponse('Access denied', status=403)
    
    # Check if file exists
    if not full_path.exists():
        # Try with .html extension if no extension provided
        if '.' not in os.path.basename(file_path):
            full_path = PROJECT_ROOT / f"{file_path}.html"
            if not full_path.exists():
                return HttpResponse('File not found', status=404)
        else:
            return HttpResponse('File not found', status=404)
    
    # Determine content type and serve accordingly
    suffix = full_path.suffix.lower()
    
    # Binary files (images)
    if suffix in ['.png', '.jpg', '.jpeg', '.gif', '.ico', '.webp']:
        try:
            return FileResponse(open(full_path, 'rb'), content_type=f'image/{suffix[1:]}')
        except Exception as e:
            return HttpResponse(f'Error reading file: {str(e)}', status=500)
    
    # SVG (can be binary or text, but we'll serve as text)
    elif suffix == '.svg':
        content_type = 'image/svg+xml'
    elif suffix == '.html':
        content_type = 'text/html'
    elif suffix == '.js':
        content_type = 'application/javascript'
    elif suffix == '.css':
        content_type = 'text/css'
    elif suffix == '.json':
        content_type = 'application/json'
    else:
        content_type = 'text/plain'
    
    # Serve text-based files
    try:
        with open(full_path, 'r', encoding='utf-8') as f:
            content = f.read()
        return HttpResponse(content, content_type=content_type)
    except UnicodeDecodeError:
        # If UTF-8 fails, try as binary
        try:
            return FileResponse(open(full_path, 'rb'), content_type=content_type)
        except Exception as e:
            return HttpResponse(f'Error reading file: {str(e)}', status=500)
    except Exception as e:
        return HttpResponse(f'Error reading file: {str(e)}', status=500)


# Mark as exempt from CSRF for static file serving (for development)
serve_frontend_file = csrf_exempt(serve_frontend_file)

