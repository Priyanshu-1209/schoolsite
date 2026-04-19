from django.shortcuts import render, redirect
from .models import Admission , Teacher , Notice , ContactMessage

BASE_STUDENTS = 150

def admissions(request):

    if request.method == "POST":
        Admission.objects.create(
            name=request.POST['name'],
            age=request.POST['age'],
            class_name=request.POST['class_name'],
            phone=request.POST['phone']
        )
        return redirect('admissions')

    new_students = Admission.objects.count()

    total_students = BASE_STUDENTS + new_students

    this_year = Admission.objects.filter(
        created_at__year=2026
    ).count()

    return render(request, 'main/admissions.html', {
        'total_students': total_students,
        'this_year': this_year
    })


def about(request):
    return render(request, 'main/about.html')

def academics(request):
    teachers = Teacher.objects.all()
    return render(request, 'main/academics.html', {
        'teachers': teachers
    })

def home(request):
    notices = Notice.objects.order_by('-created_at')[:5]
    
    return render(request, 'main/home.html', {
        'notices': notices
    })


def contact(request):
    if request.method == "POST":
        name = request.POST.get("name")
        email = request.POST.get("email")
        mobile = request.POST.get("mobile")
        message = request.POST.get("message")

        ContactMessage.objects.create(
            name=name,
            email=email,
            mobile=mobile,
            message=message
        )

        return redirect('contact')

    return render(request, 'main/contact.html')