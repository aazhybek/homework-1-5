from django.shortcuts import render

def job_list(request):
    context = {
        'project_name': 'Freelance Express',
        'jobs': ['Создать логотип', 'Написать бота на Python', 'Верстка лендинга']
    }
    return render(request, 'jobs/index.html', context)