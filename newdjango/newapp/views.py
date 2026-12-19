from django.shortcuts import render,redirect
from .models import ModelBase
from .forms import StudentsForm
from django.contrib.auth.models import User

from django.contrib.auth import authenticate, login
# Create your views here.
def home(request):
    s=ModelBase.objects.all()
    return render(request, 'home.html',{"data":s})

def second(request):
    d=ModelBase.objects.filter(age=19).exists()
    print(d)
    return render(request,'next.html')


def third(request):
    student=["Arun","Prakash","deva","Hari"]
    return render(request,'condition.html',{"list":student})

def fourth(request):
    f = StudentsForm()
    if request.method == 'POST':
            form = StudentsForm(request.POST)
            if form.is_valid():
                form.save()
                return redirect('startpage')

    return render(request,'forms.html',{"form":f})

def edit(request, id):
    if request.method == 'POST':

        form = StudentsForm(request.POST)

        if form.is_valid():
            form.save()
            return redirect('startpage')
    else:
        student = ModelBase.objects.get(id=id)

        form = StudentsForm(instance=student)

    return render(request, 'edit.html', {'form': form})


def delete(request, id):

    student = ModelBase.objects.get(id=id)

    if request.method=="POST":
        student.delete()
        return redirect('startpage')
   

    return render(request,'delete.html',{"std":student})

def register(request):
      if request.method == 'POST':

        u = request.POST.get('username')
        p = request.POST.get('password')

        User.objects.create_user(
            username=u,
            password=p,
        )

        return redirect('login')
      
      return render(request,'register.html')


def user_login(request):

    if request.method == 'POST':

        username = request.POST.get('username')
        password = request.POST.get('password')

        user = authenticate(
            request,
            username=username,
            password=password
        )

        if user is not None:

            login(request, user)

            return redirect('startpage')

        else:
            return render(request, 'login.html', {
                'error': 'Invalid username or password'
            })

    return render(request, 'login.html')


from django.contrib.auth import logout

def user_logout(request):

    logout(request)

    return redirect('login')

