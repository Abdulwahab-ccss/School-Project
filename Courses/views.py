from django.shortcuts import render
from django.http import HttpResponse

def Welcome_View(request):
    context = {
        'name': 'Abdulwahab'
    }
    return render(request, 'Welcome.html', context)

def Courses_Info(request):
    return HttpResponse("Courses Info Page")