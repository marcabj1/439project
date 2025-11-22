from django.contrib import admin
from .models import Doctor, Review

@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = ['name', 'specialty', 'city', 'hospital', 'consultation_fee', 'rating', 'reviews_count']
    list_filter = ['specialty', 'city']
    search_fields = ['name', 'hospital', 'city']
    ordering = ['-rating', '-years_experience']

@admin.register(Review)
class ReviewAdmin(admin.ModelAdmin):
    list_display = ['doctor', 'patient_name', 'rating', 'created_at']
    list_filter = ['rating', 'created_at']
    search_fields = ['doctor__name', 'patient_name', 'comment']
    ordering = ['-created_at']
