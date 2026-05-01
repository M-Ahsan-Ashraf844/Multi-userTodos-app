from django.shortcuts import render,redirect,get_object_or_404
from django.contrib.auth.forms import UserCreationForm,AuthenticationForm
from django.contrib.auth import login,logout
from django.contrib.auth.decorators import login_required
from .form import modelform
from .models import task


# Create your views here.
def signup_view(request):
    if request.method =='POST':
        form=UserCreationForm(request.POST)
        if form.is_valid():
            user=form.save()
            login(request,user)
            return redirect('base')
    else:
        initial_data={'username':'','email':'','password1':'','password2':''}
        form=UserCreationForm(initial=initial_data)
    return render(request,'auth/signup.html',{"form":form})

def login_view(request):
    if request.method=='POST':
        form = AuthenticationForm(request, data=request.POST)
        if form.is_valid():
            user=form.get_user()
            login(request,user)
            return redirect('base')

    else:
        initial_data={'username':'','password':''}
        form=AuthenticationForm(initial=initial_data)
    return render(request,'auth/login.html',{'form':form})

@login_required
def dashboard_view(request):
    tasks = task.objects.filter(author=request.user)
    if request.method == "POST":
        form = modelform(request.POST)
        if form.is_valid():
           task1 = form.save(commit=False) 
           task1.author = request.user 
           task1.save()  
           form=modelform()
    else:
        form = modelform()

    return render(request,'base.html', {'tasks': tasks,'form':form })

def logout_view(request):
    logout(request)
    return redirect('login')

def delete_task(request,task_id):
    tasks = get_object_or_404(task, id=task_id)
    tasks.delete()
    return redirect('base')

def update_task(request, task_id):
    Task = get_object_or_404(task, id=task_id)
    form = modelform(instance=Task)
    Task.delete()
    return render(request, 'base.html' ,{'form':form})

