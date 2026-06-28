import os
import sys
from datetime import date

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(BASE_DIR, 'apps'))
os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'edura.settings')

import django

django.setup()

from django.conf import settings
settings.ALLOWED_HOSTS = ['testserver', 'localhost', '127.0.0.1']

from student_management.models import Student
from django.test import Client
from django.urls import reverse
import base64

client = Client()
student = Student.objects.first()
if not student:
    student = Student.objects.create(
        first_name='Test',
        last_name='User',
        birth_date=date(2000, 1, 1),
        gender='M',
        current_academic_level='P.1',
        enrollment_status='active',
    )

url = reverse('student:ajax_update_student_profile_picture')
dummy_image = 'data:image/png;base64,' + base64.b64encode(b'test').decode()
response = client.post(url, data={'student_id': str(student.id), 'image': dummy_image}, content_type='application/json')
print('url:', url)
print('status:', response.status_code)
print('content-type:', response.get('Content-Type', 'none'))
print('body:', response.content[:400])
