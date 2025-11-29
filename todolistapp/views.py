from django.shortcuts import redirect, render
from django.template.context_processors import request
from django.http import HttpRequest, HttpResponse
from todolistapp.models import Todoapp

# Create your views here.
def todolist(request):
    lists = {"todo_list":Todoapp.objects.all()}
    return render(request,"todo_list.html",lists)


def insert_todo(request:HttpRequest):
    todo = Todoapp(content=request.POST["content"])
    todo.save()
    return redirect("/list")

def delete_todo(request,todo_id):
    delete_id = Todoapp.objects.get(id=todo_id)
    delete_id.delete()
    return redirect("/list")