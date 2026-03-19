from django.shortcuts import render
from .models import Task

def task_list(request):
    tasks = Task.objects.all()  # lấy tất cả task từ database
    return render(request, 'base/task_list.html', {'tasks': tasks})
