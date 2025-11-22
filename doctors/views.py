from rest_framework import viewsets, status, filters
from rest_framework.decorators import action
from rest_framework.response import Response
from django.db.models import Q
from .models import Doctor, Review
from .serializers import DoctorSerializer, DoctorListSerializer, ReviewSerializer

class DoctorViewSet(viewsets.ModelViewSet):
    queryset = Doctor.objects.all()
    serializer_class = DoctorSerializer
    filter_backends = [filters.SearchFilter, filters.OrderingFilter]
    search_fields = ['name', 'specialty', 'city', 'hospital']
    ordering_fields = ['rating', 'consultation_fee', 'years_experience']
    
    def get_serializer_class(self):
        if self.action == 'list':
            return DoctorListSerializer
        return DoctorSerializer
    
    @action(detail=False, methods=['post'])
    def recommend(self, request):
        """
        Recommendation engine endpoint
        POST /api/doctors/recommend/
        
        Request body:
        {
            "specialty": "cardiology",  // optional
            "city": "New York",          // optional
            "max_fee": 2000,             // optional
            "min_rating": 4.0,           // optional
            "user_location": "123 Main St, New York"  // optional - for proximity
        }
        """
        specialty = request.data.get('specialty', None)
        city = request.data.get('city', None)
        max_fee = request.data.get('max_fee', None)
        min_rating = request.data.get('min_rating', None)
        user_location = request.data.get('user_location', None)
        
        # Start with all doctors
        doctors = Doctor.objects.all()
        
        # Apply filters
        if specialty:
            doctors = doctors.filter(specialty=specialty)
        
        if city:
            doctors = doctors.filter(city__icontains=city)
        
        if max_fee:
            try:
                max_fee = float(max_fee)
                doctors = doctors.filter(consultation_fee__lte=max_fee)
            except ValueError:
                pass
        
        if min_rating:
            try:
                min_rating = float(min_rating)
                doctors = doctors.filter(rating__gte=min_rating)
            except ValueError:
                pass
        
        # Order by rating and experience
        doctors = doctors.order_by('-rating', '-years_experience')
        
        # Limit to top 10 recommendations
        doctors = doctors[:10]
        
        serializer = DoctorListSerializer(doctors, many=True)
        
        return Response({
            'count': len(serializer.data),
            'recommendations': serializer.data,
            'filters_applied': {
                'specialty': specialty,
                'city': city,
                'max_fee': max_fee,
                'min_rating': min_rating
            }
        })
    
    @action(detail=False, methods=['get'])
    def search_by_specialty(self, request):
        """
        Search doctors by specialty
        GET /api/doctors/search_by_specialty/?specialty=cardiology
        """
        specialty = request.query_params.get('specialty', None)
        
        if not specialty:
            return Response(
                {'error': 'Specialty parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        doctors = Doctor.objects.filter(specialty=specialty)
        serializer = DoctorListSerializer(doctors, many=True)
        
        return Response(serializer.data)
    
    @action(detail=False, methods=['get'])
    def search_by_city(self, request):
        """
        Search doctors by city
        GET /api/doctors/search_by_city/?city=New York
        """
        city = request.query_params.get('city', None)
        
        if not city:
            return Response(
                {'error': 'City parameter is required'},
                status=status.HTTP_400_BAD_REQUEST
            )
        
        doctors = Doctor.objects.filter(city__icontains=city)
        serializer = DoctorListSerializer(doctors, many=True)
        
        return Response(serializer.data)
    
    @action(detail=True, methods=['post'])
    def add_review(self, request, pk=None):
        """
        Add a review for a doctor
        POST /api/doctors/{id}/add_review/
        
        Request body:
        {
            "patient_name": "John Doe",
            "rating": 5,
            "comment": "Excellent doctor!"
        }
        """
        doctor = self.get_object()
        serializer = ReviewSerializer(data=request.data)
        
        if serializer.is_valid():
            review = serializer.save(doctor=doctor)
            
            # Update doctor's average rating
            all_reviews = doctor.reviews.all()
            total_rating = sum(r.rating for r in all_reviews)
            doctor.rating = total_rating / len(all_reviews)
            doctor.reviews_count = len(all_reviews)
            doctor.save()
            
            return Response(serializer.data, status=status.HTTP_201_CREATED)
        
        return Response(serializer.errors, status=status.HTTP_400_BAD_REQUEST)

class ReviewViewSet(viewsets.ModelViewSet):
    queryset = Review.objects.all()
    serializer_class = ReviewSerializer
    
    def get_queryset(self):
        queryset = Review.objects.all()
        doctor_id = self.request.query_params.get('doctor_id', None)
        
        if doctor_id:
            queryset = queryset.filter(doctor_id=doctor_id)
        
        return queryset
