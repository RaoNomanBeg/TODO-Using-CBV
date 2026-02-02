from django.shortcuts import render
from django.views.generic import ListView,CreateView, UpdateView,DeleteView
from .models import Todo
# Create your views here.

class todolistview(ListView):
    model = Todo
    template_name = 'todo/todo_list.html'
    context_object_name = 'todos'

class todocreateview(CreateView):
    # print ("all_data", Todo.objects.all())  
    model=Todo
    fields=['title','description','completed']
    template_name='todo/todo_form.html'
    success_url='/'

class todoupdateview(UpdateView):
    model = Todo
    fields = ['title', 'description', 'completed']
    template_name = 'todo/todo_form.html'
    success_url = '/'

class tododeleteview(DeleteView):
    model=Todo
    template_name='todo/todo_confirm_delete.html'
    success_url='/'