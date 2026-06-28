from django.shortcuts import render
from django.db.models import Count
from student_management.models import Student

# Create your views here.
def index(request):
    total = Student.objects.count()
    qs = Student.objects.values('enrollment_status').annotate(count=Count('id'))
    counts_map = {item['enrollment_status']: item['count'] for item in qs}
    enrollment_counts = {
        'active': counts_map.get('active', 0),
        'transferred': counts_map.get('transferred', 0),
        'dismissed': counts_map.get('dismissed', 0),
        'graduated':counts_map.get('graduated',0),
        'total': total,
    }

    return render(request, 'main/index.html', {'enrollment_counts': enrollment_counts})