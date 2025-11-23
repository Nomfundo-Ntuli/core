from django.shortcuts import render, redirect
from .models import Task
from .forms import TaskForm

def home(request):
    tasks = Task.objects.all()
    form = TaskForm()
    return render(request, 'todoapp/index.html', {'tasks': tasks, 'form': form})

def add_task(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
    return redirect('home')

def delete_task(request, id):
    task = Task.objects.get(id=id)
    task.delete()
    return redirect('home')
