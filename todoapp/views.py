from django.shortcuts import render,redirect
from datetime import datetime
# Create your views here.
from .models import  Task
def index(request):
    return render(request,'index.html')


def addpage(request):
    if request.method == "POST":
        task_name = request.POST['task_name']
        Task.objects.create(task_name=task_name)   # only task_name dena hai
        return redirect('showpage')                # save hone ke baad showpage par le jao
    return render(request, 'index.html')

def showpage(request):
    obj=Task.objects.all()
    return render(request,'show.html',{'obj':obj})

from datetime import datetime

def editpage(request, id):
    obj = Task.objects.get(id=id)
    if request.method == "POST":
        obj.task_name = request.POST['task_name']
        t = request.POST['time']       # e.g. "04:34"
        d = request.POST['date']       # e.g. "2025-09-01"
        # combine into datetime string
        obj.date = d
        obj.time = t
        obj.save()
        return redirect('showpage')
    return render(request, 'update.html', {'task': obj})


def deletepage(request,id):
    obj=Task.objects.get(id=id)
    obj.delete()
    return redirect('showpage')


