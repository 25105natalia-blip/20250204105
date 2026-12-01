
from django.shortcuts import render, redirect
from django.contrib import messages

from .models import (
    Profile,
    Education,
    Skill,
    Project,
    Experience
)

from .forms import ContactForm


def home(request):
    profile = Profile.objects.first()

    education = Education.objects.all().order_by('-start_year')
    skills = Skill.objects.all()
    projects = Project.objects.all().order_by('-created_at')
    experiences = Experience.objects.all().order_by('-start_date')

    if request.method == 'POST':
        form = ContactForm(request.POST)

        if form.is_valid():
            form.save()
            messages.success(
                request,
                'Obrigadu! Ita nia mensajen simu ona.'
            )
            return redirect('home')

    else:
        form = ContactForm()

    context = {
        'profile': profile,
        'education': education,
        'skills': skills,
        'projects': projects,
        'experiences': experiences,
        'form': form,
    }

    return render(request, 'portfolio/index.html', context)

