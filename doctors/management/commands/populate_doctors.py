from django.core.management.base import BaseCommand
from doctors.models import Doctor, Review
from decimal import Decimal

class Command(BaseCommand):
    help = 'Populate database with sample doctor data'

    def handle(self, *args, **kwargs):
        self.stdout.write('Populating database with sample data...')
        
        # Clear existing data
        Doctor.objects.all().delete()
        Review.objects.all().delete()
        
        # Sample doctors data
        doctors_data = [
            {
                'name': 'Sarah Johnson',
                'specialty': 'cardiology',
                'city': 'New York',
                'address': '123 Medical Plaza, Manhattan, NY 10001',
                'hospital': 'New York Presbyterian Hospital',
                'phone': '+1-212-555-0101',
                'email': 'dr.johnson@nyph.org',
                'consultation_fee': Decimal('1500.00'),
                'years_experience': 15,
                'rating': Decimal('4.8'),
                'reviews_count': 45,
                'available_days': 'Monday, Wednesday, Friday',
                'available_hours': '9:00 AM - 5:00 PM'
            },
            {
                'name': 'Michael Chen',
                'specialty': 'neurology',
                'city': 'Los Angeles',
                'address': '456 Healthcare Dr, Los Angeles, CA 90001',
                'hospital': 'Cedars-Sinai Medical Center',
                'phone': '+1-323-555-0202',
                'email': 'dr.chen@cedars.org',
                'consultation_fee': Decimal('1800.00'),
                'years_experience': 20,
                'rating': Decimal('4.9'),
                'reviews_count': 67,
                'available_days': 'Tuesday, Thursday, Saturday',
                'available_hours': '8:00 AM - 4:00 PM'
            },
            {
                'name': 'Emily Williams',
                'specialty': 'pediatrics',
                'city': 'Chicago',
                'address': '789 Children\'s Way, Chicago, IL 60601',
                'hospital': 'Ann & Robert H. Lurie Children\'s Hospital',
                'phone': '+1-312-555-0303',
                'email': 'dr.williams@luriechildrens.org',
                'consultation_fee': Decimal('1200.00'),
                'years_experience': 12,
                'rating': Decimal('4.7'),
                'reviews_count': 89,
                'available_days': 'Monday, Tuesday, Wednesday, Thursday, Friday',
                'available_hours': '9:00 AM - 6:00 PM'
            },
            {
                'name': 'Robert Martinez',
                'specialty': 'orthopedics',
                'city': 'Houston',
                'address': '321 Sports Medicine Blvd, Houston, TX 77001',
                'hospital': 'Houston Methodist Hospital',
                'phone': '+1-713-555-0404',
                'email': 'dr.martinez@houstonmethodist.org',
                'consultation_fee': Decimal('1600.00'),
                'years_experience': 18,
                'rating': Decimal('4.6'),
                'reviews_count': 54,
                'available_days': 'Monday, Wednesday, Friday',
                'available_hours': '10:00 AM - 6:00 PM'
            },
            {
                'name': 'Lisa Anderson',
                'specialty': 'dermatology',
                'city': 'San Francisco',
                'address': '555 Skin Care Center, San Francisco, CA 94101',
                'hospital': 'UCSF Medical Center',
                'phone': '+1-415-555-0505',
                'email': 'dr.anderson@ucsf.edu',
                'consultation_fee': Decimal('1300.00'),
                'years_experience': 10,
                'rating': Decimal('4.5'),
                'reviews_count': 72,
                'available_days': 'Tuesday, Thursday',
                'available_hours': '11:00 AM - 7:00 PM'
            },
            {
                'name': 'David Brown',
                'specialty': 'general_surgery',
                'city': 'Boston',
                'address': '888 Surgery Center, Boston, MA 02101',
                'hospital': 'Massachusetts General Hospital',
                'phone': '+1-617-555-0606',
                'email': 'dr.brown@mgh.harvard.edu',
                'consultation_fee': Decimal('2000.00'),
                'years_experience': 25,
                'rating': Decimal('4.9'),
                'reviews_count': 103,
                'available_days': 'Monday, Tuesday, Wednesday, Thursday',
                'available_hours': '7:00 AM - 3:00 PM'
            },
            {
                'name': 'Jennifer Lee',
                'specialty': 'psychiatry',
                'city': 'Seattle',
                'address': '222 Mental Health Plaza, Seattle, WA 98101',
                'hospital': 'UW Medicine',
                'phone': '+1-206-555-0707',
                'email': 'dr.lee@uwmedicine.org',
                'consultation_fee': Decimal('1400.00'),
                'years_experience': 14,
                'rating': Decimal('4.8'),
                'reviews_count': 61,
                'available_days': 'Monday, Wednesday, Friday, Saturday',
                'available_hours': '9:00 AM - 5:00 PM'
            },
            {
                'name': 'James Wilson',
                'specialty': 'oncology',
                'city': 'Philadelphia',
                'address': '999 Cancer Treatment Center, Philadelphia, PA 19101',
                'hospital': 'Hospital of the University of Pennsylvania',
                'phone': '+1-215-555-0808',
                'email': 'dr.wilson@pennmedicine.upenn.edu',
                'consultation_fee': Decimal('1900.00'),
                'years_experience': 22,
                'rating': Decimal('4.9'),
                'reviews_count': 78,
                'available_days': 'Tuesday, Wednesday, Thursday',
                'available_hours': '8:00 AM - 4:00 PM'
            },
            {
                'name': 'Maria Garcia',
                'specialty': 'internal_medicine',
                'city': 'Miami',
                'address': '444 Primary Care Blvd, Miami, FL 33101',
                'hospital': 'Jackson Memorial Hospital',
                'phone': '+1-305-555-0909',
                'email': 'dr.garcia@jhsmiami.org',
                'consultation_fee': Decimal('1100.00'),
                'years_experience': 16,
                'rating': Decimal('4.7'),
                'reviews_count': 92,
                'available_days': 'Monday, Tuesday, Wednesday, Thursday, Friday',
                'available_hours': '9:00 AM - 5:00 PM'
            },
            {
                'name': 'Thomas Taylor',
                'specialty': 'ophthalmology',
                'city': 'Denver',
                'address': '777 Eye Care Center, Denver, CO 80201',
                'hospital': 'UCHealth University of Colorado Hospital',
                'phone': '+1-720-555-1010',
                'email': 'dr.taylor@uchealth.org',
                'consultation_fee': Decimal('1350.00'),
                'years_experience': 13,
                'rating': Decimal('4.6'),
                'reviews_count': 58,
                'available_days': 'Monday, Wednesday, Friday',
                'available_hours': '10:00 AM - 6:00 PM'
            },
            # Additional doctors with fees under $2000
            {
                'name': 'Amanda Rodriguez',
                'specialty': 'cardiology',
                'city': 'New York',
                'address': '567 Heart Clinic, Brooklyn, NY 11201',
                'hospital': 'NYU Langone Health',
                'phone': '+1-212-555-1111',
                'email': 'dr.rodriguez@nyulangone.org',
                'consultation_fee': Decimal('1700.00'),
                'years_experience': 17,
                'rating': Decimal('4.7'),
                'reviews_count': 43,
                'available_days': 'Tuesday, Thursday',
                'available_hours': '9:00 AM - 5:00 PM'
            },
            {
                'name': 'Christopher Davis',
                'specialty': 'orthopedics',
                'city': 'New York',
                'address': '890 Sports Medicine, Queens, NY 11354',
                'hospital': 'Hospital for Special Surgery',
                'phone': '+1-212-555-1212',
                'email': 'dr.davis@hss.edu',
                'consultation_fee': Decimal('1950.00'),
                'years_experience': 19,
                'rating': Decimal('4.8'),
                'reviews_count': 76,
                'available_days': 'Monday, Wednesday, Friday',
                'available_hours': '8:00 AM - 4:00 PM'
            },
        ]
        
        # Create doctors
        created_doctors = []
        for doctor_data in doctors_data:
            doctor = Doctor.objects.create(**doctor_data)
            created_doctors.append(doctor)
            self.stdout.write(self.style.SUCCESS(f'Created doctor: Dr. {doctor.name}'))
        
        # Create sample reviews for some doctors
        reviews_data = [
            {
                'doctor': created_doctors[0],
                'patient_name': 'John Doe',
                'rating': 5,
                'comment': 'Excellent cardiologist! Very thorough examination and clear explanations.'
            },
            {
                'doctor': created_doctors[0],
                'patient_name': 'Jane Smith',
                'rating': 5,
                'comment': 'Dr. Johnson saved my life. Highly recommended!'
            },
            {
                'doctor': created_doctors[1],
                'patient_name': 'Mike Brown',
                'rating': 5,
                'comment': 'Best neurologist in LA. Very knowledgeable and caring.'
            },
            {
                'doctor': created_doctors[2],
                'patient_name': 'Sarah Wilson',
                'rating': 5,
                'comment': 'My kids love Dr. Williams. She\'s so patient and gentle with them.'
            },
            {
                'doctor': created_doctors[3],
                'patient_name': 'Tom Anderson',
                'rating': 4,
                'comment': 'Fixed my knee injury. Recovery was faster than expected.'
            },
        ]
        
        for review_data in reviews_data:
            Review.objects.create(**review_data)
            self.stdout.write(self.style.SUCCESS(f'Created review for Dr. {review_data["doctor"].name}'))
        
        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully created {len(created_doctors)} doctors and {len(reviews_data)} reviews!'))
