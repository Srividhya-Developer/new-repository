# Create your views here.
# ocr_app/views.py

from django.shortcuts import render
from .forms import ImageUploadForm
from PIL import Image
import pytesseract

'''def upload_image(request):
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
    
    return render(request, 'ocr_app/index.html', {'form': form, 'extracted_text': extracted_text})'''



def upload_image(request):
    extracted_text = None
    image_url = None
    if request.method == 'POST':
        form = ImageUploadForm(request.POST, request.FILES)
        if form.is_valid():
            instance = form.save()
            # Open the image
            img = Image.open(instance.image.path)
            # Perform OCR
            extracted_text = pytesseract.image_to_string(img)
            # Get the URL of the uploaded image
            image_url = instance.image.url
    else:
        form = ImageUploadForm()
    
    return render(request, 'ocr_app/index.html', {
        'form': form,
        'extracted_text': extracted_text,
        'image_url': image_url
    })