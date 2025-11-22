from django.db import models

class Doctor(models.Model):
    SPECIALTIES = [
        ('cardiology', 'Cardiology'),
        ('dermatology', 'Dermatology'),
        ('neurology', 'Neurology'),
        ('orthopedics', 'Orthopedics'),
        ('pediatrics', 'Pediatrics'),
        ('psychiatry', 'Psychiatry'),
        ('general_surgery', 'General Surgery'),
        ('internal_medicine', 'Internal Medicine'),
        ('oncology', 'Oncology'),
        ('ophthalmology', 'Ophthalmology'),
    ]
    
    name = models.CharField(max_length=200)
    specialty = models.CharField(max_length=50, choices=SPECIALTIES)
    city = models.CharField(max_length=100)
    address = models.TextField()
    hospital = models.CharField(max_length=200)
    phone = models.CharField(max_length=20)
    email = models.EmailField()
    consultation_fee = models.DecimalField(max_digits=10, decimal_places=2)
    years_experience = models.IntegerField()
    rating = models.DecimalField(max_digits=3, decimal_places=2, default=0.0)
    reviews_count = models.IntegerField(default=0)
    available_days = models.CharField(max_length=200, help_text="e.g., Monday, Wednesday, Friday")
    available_hours = models.CharField(max_length=100, help_text="e.g., 9:00 AM - 5:00 PM")
    created_at = models.DateTimeField(auto_now_add=True)
    updated_at = models.DateTimeField(auto_now=True)
    
    class Meta:
        ordering = ['-rating', '-years_experience']
        
    def __str__(self):
        return f"Dr. {self.name} - {self.get_specialty_display()}"

class Review(models.Model):
    doctor = models.ForeignKey(Doctor, on_delete=models.CASCADE, related_name='reviews')
    patient_name = models.CharField(max_length=100)
    rating = models.IntegerField(choices=[(i, i) for i in range(1, 6)])
    comment = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)
    
    class Meta:
        ordering = ['-created_at']
        
    def __str__(self):
        return f"Review by {self.patient_name} for Dr. {self.doctor.name}"
