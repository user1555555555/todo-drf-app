from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response
from .models import Task
from .serializers import TaskSerializer

class TaskViewSet(viewsets.ModelViewSet):
    queryset = Task.objects.all()
    serializer_class = TaskSerializer
    
    @action(detail=True, methods=['post'])
    def done(self, request, pk=None):
        task = self.get_object()
        task.mark_done()
        return Response({'status': 'task marked as done', 'task': TaskSerializer(task).data})
    
    @action(detail=False, methods=['get'])
    def active(self, request):
        active_tasks = Task.objects.filter(done=False)
        serializer = self.get_serializer(active_tasks, many=True)
        return Response(serializer.data)