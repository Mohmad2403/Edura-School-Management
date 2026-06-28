from django.db import models
import uuid
# Create your models here.
class Student(models.Model):
    
    GENDER_CHOICES=(
        ('M','Male'),
        ('F','Female')
    )
    ACADEMIC_LEVEL_CHOICES=(
        ('P.1','primary 1'),
        ('P.2','primary 2'),
        ('P.3','primary 3'),
        ('P.4','primary 4'),
        ('P.5','primary 5'),    
    )
    ENROLLMENT_STATUS_CHOICES=(
        ('active','Active'),
        ('dismissed','Dismissed'),
        ('graduated','Graduated'),
        ('transferred','Transferred'),
        
    )
    id = models.UUIDField(primary_key=True,default=uuid.uuid4,editable=False)
    first_name=models.CharField('first name',max_length=50)
    last_name=models.CharField('last name',max_length=50)
    birth_date=models.DateField('birth date')
    gender=models.CharField('gender',max_length=10,choices=GENDER_CHOICES,default='M')
    current_academic_level=models.CharField('current academic level',max_length=10,choices=ACADEMIC_LEVEL_CHOICES)
    enrollment_status=models.CharField('enrollment status',max_length=20,choices=ENROLLMENT_STATUS_CHOICES)
    photo=models.ImageField('photo',upload_to='students/photos',blank=True,null=True)
    
    created_at=models.DateTimeField(auto_now_add=True)
    updated_at=models.DateTimeField(auto_now=True)
    class Meta:
        permissions = (
            ('view_enrollment_counts', 'Can view enrollment counts on dashboard'),
        )
    
    def __str__(self):
        return f'{self.first_name} {self.last_name}'
    
    def get_age(self):
        from datetime import date
        today= date.today()
        age = today.year - self.birth_date.year - (
            (today.month, today.day) < (self.birth_date.month, self.birth_date.day)
        )
        return age
        