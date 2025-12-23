from django.shortcuts import render, redirect
from main.forms import *

def Home(request):
    return render(request, 'home.html')

def Studentlarview(request):
    studentlar = Student.objects.all()

    context = {
        "studentlar": studentlar
    }
    return render(request, "studentlar.html", context)

def Studentinfoview(request, student_id):
    student = Student.objects.get(id=student_id)

    context = {
        "student": student
    }
    return render(request, 'studentcha.html', context)

def Studentkatta(request):
    studentlar = Student.objects.filter(yosh__gt=20)

    context = {
        'studentlar': studentlar
    }
    return render(request, 'studentkatta.html', context)

def Rejalarview(request):
    rejalar = Reja.objects.all()


    if request.method == "POST":
        form = RejaForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/rejalar/')
    else:
        form = RejaForm()

    context = {
        'rejalar': rejalar,
        'form': form,
    }

    return render(request, 'rejalar.html', context)



def Rejaochirishview(request, reja_id):
    rejalar = Student.objects.get(id=reja_id)
    rejalar.delete()
    return redirect('/rejalar/')

def Bajarilmagan_rejaview(request):
    rejalar = Reja.objects.filter(bajarildi=False)

    context = {
        'rejalar': rejalar
    }
    return render(request, 'bajarilmaganrejalar.html', context)

def Kamidakursview(request):
    kurslar = Student.objects.filter(kurs__gt=3)

    context = {
        'kurslar': kurslar
    }
    return render(request, 'kamidakurs.html', context)