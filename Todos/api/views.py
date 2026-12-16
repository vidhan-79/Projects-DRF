from django.db import transaction
from django.db.models import F
from rest_framework.generics import ListCreateAPIView, RetrieveUpdateDestroyAPIView
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.reverse import reverse
from .models import todo, TaskCounter
from .serializers import TodoSerializer


class TodoListCreateView(ListCreateAPIView):
    serializer_class = TodoSerializer

    @transaction.atomic
    def perform_create(self, serializer):
        user = self.request.user
        counter, _ = TaskCounter.objects.get_or_create(user=user)
        TaskCounter.objects.filter(pk=counter.pk).update(last_number=F('last_number') + 1)
        counter.refresh_from_db()
        serializer.save(User=user, task_number=counter.last_number)

    def get_queryset(self):
        return todo.objects.filter(User=self.request.user).order_by('task_number')


class TodoRetrieveUpdateDestroyView(RetrieveUpdateDestroyAPIView):
    serializer_class = TodoSerializer
    lookup_field = 'task_number'

    def get_queryset(self):
        return todo.objects.filter(User=self.request.user)


class rootAPIView(APIView):
    def get(self, request):
        return Response({"todo-list-create": reverse('todo-list-create', request=request)})
