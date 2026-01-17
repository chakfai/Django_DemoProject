from django.shortcuts import render, redirect, get_object_or_404
from django.views.decorators.http import require_http_methods
from .models import Task
from .forms import TaskForm


def task_list(request):
    """Display all tasks"""
    tasks = Task.objects.all()
    context = {'tasks': tasks}
    return render(request, 'tasks/task_list.html', context)


def task_detail(request, pk):
    """Display a single task"""
    task = get_object_or_404(Task, pk=pk)
    context = {'task': task}
    return render(request, 'tasks/task_detail.html', context)


@require_http_methods(["GET", "POST"])
def task_create(request):
    """Create a new task"""
    if request.method == 'POST':
        form = TaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('task-list')
    else:
        form = TaskForm()
    
    context = {'form': form, 'title': 'Create Task'}
    return render(request, 'tasks/task_form.html', context)


@require_http_methods(["GET", "POST"])
def task_update(request, pk):
    """Update an existing task"""
    task = get_object_or_404(Task, pk=pk)
    
    if request.method == 'POST':
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('task-detail', pk=task.pk)
    else:
        form = TaskForm(instance=task)
    
    context = {'form': form, 'task': task, 'title': 'Update Task'}
    return render(request, 'tasks/task_form.html', context)


@require_http_methods(["POST"])
def task_delete(request, pk):
    """Delete a task"""
    task = get_object_or_404(Task, pk=pk)
    task.delete()
    return redirect('task-list')

