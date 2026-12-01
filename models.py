
from django.db import models


class Profile(models.Model):
    full_name = models.CharField(max_length=150)
    profession = models.CharField(max_length=150)
    biography = models.TextField()
    birth_date = models.DateField(blank=True, null=True)
    birthplace = models.CharField(max_length=150)
    email = models.EmailField()
    phone = models.CharField(max_length=30)
    address = models.CharField(max_length=200, blank=True)
    profile_image = models.ImageField(
        upload_to='profile/', blank=True, null=True
    )
    cv_file = models.FileField(
        upload_to='cv/', blank=True, null=True
    )

    def __str__(self):
        return self.full_name


class Education(models.Model):
    institution = models.CharField(max_length=200)
    level = models.CharField(max_length=100)
    start_year = models.IntegerField()
    end_year = models.IntegerField(blank=True, null=True)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.institution


class Skill(models.Model):
    name = models.CharField(max_length=100)
    percentage = models.IntegerField(default=50)
    description = models.TextField(blank=True)

    def __str__(self):
        return self.name


class Project(models.Model):
    title = models.CharField(max_length=200)
    description = models.TextField()
    image = models.ImageField(
        upload_to='projects/', blank=True, null=True
    )
    technologies = models.CharField(max_length=250)
    project_link = models.URLField(blank=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title


class Experience(models.Model):
    company = models.CharField(max_length=200)
    position = models.CharField(max_length=150)
    start_date = models.DateField()
    end_date = models.DateField(blank=True, null=True)
    description = models.TextField()

    def __str__(self):
        return self.company


class ContactMessage(models.Model):
    name = models.CharField(max_length=150)
    email = models.EmailField()
    subject = models.CharField(max_length=200)
    message = models.TextField()
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.name



