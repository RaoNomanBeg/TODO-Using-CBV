from django.urls import path
from . import views

urlpatterns=[
    path('',views.todolistview.as_view(),name='todo-list'),
    path('create/',views.todocreateview.as_view(),name='todo-create'),
    path('update/<int:pk>/',views.todoupdateview.as_view(),name='todo-update'),
    path('delete/<int:pk>/',views.tododeleteview.as_view(),name='todo-delete'),
]