from django.contrib import admin
from .models import AboutMe, LearningJourney

# Register your models here.

@admin.register(AboutMe)
class AboutMeAdmin(admin.ModelAdmin):
    list_display = ('full_name', 'student_id', 'course', 'email')

@admin.register(LearningJourney)
class LearningJourneyAdmin(admin.ModelAdmin):
    list_display = ('title', 'date')
    ordering = ('-date',)
