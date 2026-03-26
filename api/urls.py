"""
URL configuration for project project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.1/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""

from django.urls import include, path
from .views import *
from rest_framework.routers import DefaultRouter

# URL Routing
router = DefaultRouter()
router.register(r'users', UserViewSet)
router.register(r'hospitals', HospitalViewSet)
router.register(r'departments', DepartmentViewSet)
router.register(r'doctors', DoctorViewSet)
router.register(r'products', ProductViewSet)
router.register(r'categories', ProductCategoryViewSet)
router.register(r'blood-donor-requests', BloodDonorRequestViewSet)
router.register(r'blood-patient-requests', BloodPatientRequestViewSet)
router.register(r'product-requests', ProductRequestViewSet)

urlpatterns = [
    path('login', login, name='login'),
    path('signup', signup, name='signup'),
    path('blood-bank',blood_bank),
    path('', include(router.urls)),
]
