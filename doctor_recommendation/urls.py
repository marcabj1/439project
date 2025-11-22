"""
URL configuration for doctor_recommendation project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/5.2/topics/http/urls/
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
from django.contrib import admin
from django.urls import path, include
from django.http import JsonResponse
from django.views.generic import TemplateView

def home(request):
    return JsonResponse({
        'message': 'Doctor Recommendation System API',
        'endpoints': {
            'demo': '/demo/',
            'admin': '/admin/',
            'api': '/api/',
            'doctors_list': '/api/doctors/',
            'doctor_detail': '/api/doctors/{id}/',
            'recommend': '/api/doctors/recommend/ (POST)',
            'search_by_specialty': '/api/doctors/search_by_specialty/?specialty=cardiology',
            'search_by_city': '/api/doctors/search_by_city/?city=NewYork',
            'add_review': '/api/doctors/{id}/add_review/ (POST)',
            'reviews': '/api/reviews/',
        }
    })

urlpatterns = [
    path('', home, name='home'),
    path('demo/', TemplateView.as_view(template_name='demo.html'), name='demo'),
    path('admin/', admin.site.urls),
    path('api/', include('doctors.urls')),
]
