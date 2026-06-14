from django.shortcuts import render
from .models import Student

# 1. Dashboard View
def dashboard(request):
    total_students = Student.objects.count()
    # Count specific courses for your KPI metrics
    bca_count = Student.objects.filter(course__iexact='BCA').count()
    cs_count = Student.objects.filter(course__iexact='Computer Science').count()
    bio_count = Student.objects.filter(course__iexact='Bio').count()
    
    context = {
        'total_students': total_students,
        'bca_count': bca_count,
        'cs_count': cs_count,
        'other_count': bio_count,
    }
    return render(request, 'students/Dashboard.html', context)

# 2. Registry/Ledger View (Make sure this matches your URL configuration)
def registry(request):
    search_query = request.GET.get('q', '')
    if search_query:
        students = Student.objects.filter(first_name__icontains=search_query) | Student.objects.filter(roll_number__icontains=search_query)
    else:
        students = Student.objects.all()
        
    return render(request, 'students/registry.html', {'students': students, 'search_query': search_query})

# 3. Analytics View
def analytics_view(request):
    bca_count = Student.objects.filter(course__iexact='BCA').count()
    cs_count = Student.objects.filter(course__iexact='Computer Science').count()
    bio_count = Student.objects.filter(course__iexact='Bio').count()
    
    context = {
        'bca_count': bca_count,
        'cs_count': cs_count,
        'bio_count': bio_count,
    }
    return render(request, 'students/analytics.html', context)

# 4. Settings View
def settings_view(request):
    return render(request, 'students/settings.html')