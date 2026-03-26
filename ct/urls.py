from django.urls import path
from .views import classify_brain_tumor

urlpatterns = [
    path('classify/', classify_brain_tumor, name='classify_brain_tumor'),
]