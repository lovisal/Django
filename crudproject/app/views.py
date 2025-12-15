from django.http import HttpResponse
from .models import Student

def create_student(request):
    Student.objects.create(name="Lovi", marks=95)
    return HttpResponse("CREATE: Student inserted successfully")

def read_student(request):
    students = Student.objects.all()
    output = ""
    for s in students:
        output += f"{s.name} - {s.marks}<br>"
    return HttpResponse("READ:<br>" + output)

def update_student(request):
    student = Student.objects.get(name="Lovi")
    student.marks = 98
    student.save()
    return HttpResponse("UPDATE: Student updated successfully")

def delete_student(request):
    student = Student.objects.get(name="Jey")
    student.delete()
    return HttpResponse("DELETE: Student deleted successfully")
