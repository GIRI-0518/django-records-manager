from django.db import models


class Course(models.Model):
    name = models.CharField(max_length=100, unique=True)
    description = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.name


class Student(models.Model):
    GENDERS = [("Male", "Male"), ("Female", "Female"), ("Other", "Other")]

    name = models.CharField("Full name", max_length=100)
    age = models.PositiveSmallIntegerField()
    email = models.EmailField(blank=True)
    phone = models.CharField("Phone number", max_length=20, blank=True)
    gender = models.CharField(max_length=10, choices=GENDERS, blank=True)
    courses = models.ManyToManyField(Course, blank=True, related_name="students")

    def __str__(self):
        return self.name
