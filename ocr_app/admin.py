# Register your models here.
# ocr_app/admin.py (optional, for admin interface)

from django.contrib import admin
from .models import UploadedImage

admin.site.register(UploadedImage)