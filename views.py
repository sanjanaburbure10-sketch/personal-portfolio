from django.shortcuts import render, redirect
from django.contrib import messages

from .models import Project, ContactMessage


def home(request):
    projects = Project.objects.all().order_by('-created_at')

    return render(request, 'portfolio/home.html', {
        'projects': projects
    })


def contact(request):
    if request.method == 'POST':
        name = request.POST.get('name')
        email = request.POST.get('email')
        message = request.POST.get('message')

        ContactMessage.objects.create(
            name=name,
            email=email,
            message=message
        )

        messages.success(
            request,
            'Thank you! Your message has been sent successfully.'
        )

        return redirect('home')

    return redirect('home')