from django.shortcuts import render, redirect, get_object_or_404
from .models import Student
from .forms import StudentForm


# Home Page
def home(request):
    return render(request, 'home.html')


# Display all students
def student_list(request):
    students = Student.objects.all()
    return render(request, 'student_list.html', {'students': students})


# Add a new student
def add_student(request):
    if request.method == 'POST':
        form = StudentForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm()

    return render(request, 'add_student.html', {'form': form})


# Update student
def update_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        form = StudentForm(request.POST, instance=student)
        if form.is_valid():
            form.save()
            return redirect('student_list')
    else:
        form = StudentForm(instance=student)

    return render(request, 'add_student.html', {'form': form})


# Delete student
def delete_student(request, id):
    student = get_object_or_404(Student, id=id)

    if request.method == 'POST':
        student.delete()
        return redirect('student_list')

    return render(request, 'delete_student.html', {'student': student})