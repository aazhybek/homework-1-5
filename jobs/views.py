from django.shortcuts import render, get_object_or_404
from .models import Job

# Список всех постов
def job_list(request):
    jobs = Job.objects.all() # Получаем все из БД
    return render(request, 'jobs/job_list.html', {'jobs': jobs})

# Детальный вид одного поста
def job_detail(request, pk):
    job = get_object_or_404(Job, pk=pk) # Получаем один заказ по ID или 404
    return render(request, 'jobs/job_detail.html', {'job': job})