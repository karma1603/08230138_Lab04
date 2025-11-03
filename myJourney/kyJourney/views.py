from django.shortcuts import render
from .models import AboutMe, LearningJourney

def index(request):
    journeys = LearningJourney.objects.all().order_by('-date')
    return render(request, 'index.html', {'journeys': journeys})

def about_me(request):
    about = AboutMe.objects.first()  # assuming only one entry
    return render(request, 'aboutMe.html', {'about': about})
