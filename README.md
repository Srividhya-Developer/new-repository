### Share Link https://grok.com/share/c2hhcmQtNA%3D%3D_833253f7-1406-4950-a566-3338b8dc65a9

create a Django application that allows users to upload an image of a vehicle and extract the vehicle number from the number plate using OCR (Optical Character Recognition) with Tesseract. The application will use Bootstrap for a modern user interface. Since this involves image processing, we'll use the `pytesseract` library for OCR and `Pillow` for image handling.


```bash
# Step 1: Set up the environment
# Install required packages (assuming Python and pip are installed)
pip install django pillow pytesseract

# Note: You also need to install Tesseract OCR on your system.
# On Ubuntu: sudo apt install tesseract-ocr
# On macOS: brew install tesseract
# On Windows: Download from https://github.com/UB-Mannheim/tesseract/wiki and add to PATH.

# Step 2: Create the Django project
django-admin startproject vehicle_ocr
cd vehicle_ocr
python manage.py startapp ocr_app
```

```python
# vehicle_ocr/settings.py (update the following sections)

INSTALLED_APPS = [
    # ... existing apps ...
    'ocr_app',
]

# Add at the end
MEDIA_URL = '/media/'
MEDIA_ROOT = BASE_DIR / 'media'
```

```python
# vehicle_ocr/urls.py

from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('ocr_app.urls')),
] + static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
```

```python
# ocr_app/urls.py (create this file)

from django.urls import path
from . import views

urlpatterns = [
    path('', views.upload_image, name='upload_image'),
]
```

```python
# ocr_app/models.py

from django.db import models

class UploadedImage(models.Model):
    image = models.ImageField(upload_to='images/')
    uploaded_at = models.DateTimeField(auto_now_add=True)
```

```python
# ocr_app/forms.py (create this file)

from django import forms
from .models import UploadedImage

class ImageUploadForm(forms.ModelForm):
    class Meta:
        model = UploadedImage
        fields = ['image']
```

```python
# ocr_app/views.py

from django.shortcuts import render
from .forms import ImageUploadForm
from PIL import Image
import pytesseract

def upload_image(request):
    extracted_text = None
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save()
            # Open the image
            img = Image.open(instance.image.path)
            # Perform OCR
            extracted_text = pytesseract.image_to_string(img)
    else:
        form = ImageUploadForm()
    
    return render(request, 'ocr_app/index.html', {'form': form, 'extracted_text': extracted_text})
```

```python
# ocr_app/admin.py (optional, for admin interface)

from django.contrib import admin
from .models import UploadedImage

admin.site.register(UploadedImage)
```

```html
<!-- ocr_app/templates/ocr_app/index.html (create directories and file) -->

<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Vehicle Number Plate OCR</title>
    <!-- Bootstrap CSS CDN -->
    <link href="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/css/bootstrap.min.css" rel="stylesheet">
</head>
<body class="bg-light">
    <div class="container mt-5">
        <div class="row justify-content-center">
            <div class="col-md-8">
                <div class="card shadow">
                    <div class="card-header bg-primary text-white">
                        <h4 class="mb-0">Upload Vehicle Image</h4>
                    </div>
                    <div class="card-body">
                        <form method="post" enctype="multipart/form-data">
                            {% csrf_token %}
                            <div class="mb-3">
                                {{ form.image.label_tag }}
                                {{ form.image }}
                                {% if form.image.help_text %}
                                    <small class="form-text text-muted">{{ form.image.help_text }}</small>
                                {% endif %}
                            </div>
                            <button type="submit" class="btn btn-primary">Upload and Extract</button>
                        </form>
                    </div>
                </div>
                {% if extracted_text %}
                <div class="card mt-4 shadow">
                    <div class="card-header bg-success text-white">
                        <h4 class="mb-0">Extracted Vehicle Number</h4>
                    </div>
                    <div class="card-body">
                        <pre class="bg-light p-3 border">{{ extracted_text }}</pre>
                        <p class="text-muted">Note: OCR accuracy depends on image quality. The extracted text may need manual verification.</p>
                    </div>
                </div>
                {% endif %}
            </div>
        </div>
    </div>
    <!-- Bootstrap JS CDN (optional for interactivity) -->
    <script src="https://cdn.jsdelivr.net/npm/bootstrap@5.3.0/dist/js/bootstrap.bundle.min.js"></script>
</body>
</html>
```

```bash
# Step 3: Run migrations and start the server
python manage.py makemigrations
python manage.py migrate
python manage.py runserver

# Access at http://127.0.0.1:8000/
# Upload an image of a vehicle number plate, and it will extract text using Tesseract OCR.
# For better accuracy on number plates, consider preprocessing the image (e.g., cropping, grayscale) in the view, but this is a basic implementation.
```