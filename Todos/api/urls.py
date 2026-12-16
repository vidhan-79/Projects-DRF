from django.urls import path
from . import views

urlpatterns = [
    path('', views.rootAPIView.as_view(), name='root'),
    path('todos/', views.TodoListCreateView.as_view(), name='todo-list-create'),
    path('todos/<int:task_number>/', views.TodoRetrieveUpdateDestroyView.as_view(), name='todo-retrieve-update-destroy'),
]
