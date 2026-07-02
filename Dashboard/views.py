from django.shortcuts import render, redirect, get_object_or_404

from .models import Student

# Create your views here.
def dashboard(request):
    students = Student.objects.all()
    return render(request, 'dashboard.html' ,{'students':students})
def add_student(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        course = request.POST.get('course')
        age = request.POST.get('age')
        email = request.POST.get('email')
        gender = request.POST.get('gender')
        
        # Create a new Student object and save it to the database
        student = Student(name=name, course=course, age=age, email=email, gender=gender)
        student.save()
        return redirect('dashboard')  # Redirect to the dashboard after adding the student
    return render(request, 'add_student.html')
def delete_student(request,id):
    student = get_object_or_404(Student,id=id)
    student.delete()
    return redirect('dashboard')  # Redirect to the dashboard after deleting the student
def update_student(request,student_id):
    student =get_object_or_404(Student,id=student_id)
    if request.method == "POST":
        student.name = request.POST.get('name')
        student.course = request.POST.get('course')
        student.age = request.POST.get('age')
        student.email = request.POST.get('email')
        student.gender = request.POST.get('gender')
        student.save()
        return redirect('dashboard')  # Redirect to the dashboard after updating the student
    return render(request, 'update_student.html', {'student': student})
            
