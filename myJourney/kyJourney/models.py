from django.db import models

# Create your models here.

# Model to store About Me information
class AboutMe(models.Model):
    full_name = models.CharField(max_length=100)
    student_id = models.CharField(max_length=20)
    course = models.CharField(max_length=100, default="B.Ed ICT")
    bio = models.TextField()
    hobbies = models.TextField(blank=True, null=True)
    email = models.EmailField(blank=True, null=True)

    def __str__(self):
        return self.full_name  # shows your name in admin


# Model to store Learning Journey entries
class LearningJourney(models.Model):
    title = models.CharField(max_length=200)
    date = models.DateField()
    description = models.TextField()

    def __str__(self):
        return f"{self.title} ({self.date})"
