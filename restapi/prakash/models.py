from django.db import models

from django.http import JsonResponse
from .models import Task

def get_tasks(request):

    tasks = Task.objects.all()

    
    status = request.GET.get('status')
    if status:
        tasks = tasks.filter(status=status)

    
    sort_by = request.GET.get('sort_by')
    if sort_by:
        tasks = tasks.order_by(sort_by)

    
    data = list(tasks.values())

    return JsonResponse(data, safe=False)

