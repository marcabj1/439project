from rest_framework import serializers
from .models import Doctor, Review

class ReviewSerializer(serializers.ModelSerializer):
    class Meta:
        model = Review
        fields = ['id', 'patient_name', 'rating', 'comment', 'created_at']
        read_only_fields = ['id', 'created_at']

class DoctorSerializer(serializers.ModelSerializer):
    reviews = ReviewSerializer(many=True, read_only=True)
    specialty_display = serializers.CharField(source='get_specialty_display', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'specialty', 'specialty_display', 'city', 'address', 
            'hospital', 'phone', 'email', 'consultation_fee', 'years_experience',
            'rating', 'reviews_count', 'available_days', 'available_hours',
            'reviews', 'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at', 'reviews_count']

class DoctorListSerializer(serializers.ModelSerializer):
    specialty_display = serializers.CharField(source='get_specialty_display', read_only=True)
    
    class Meta:
        model = Doctor
        fields = [
            'id', 'name', 'specialty', 'specialty_display', 'city', 'hospital',
            'consultation_fee', 'rating', 'reviews_count', 'years_experience'
        ]
