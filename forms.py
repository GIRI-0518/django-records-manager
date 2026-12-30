from django import forms

from .models import Course, Student


class StudentForm(forms.ModelForm):
    class Meta:
        model = Student
        fields = ["name", "age", "email", "phone", "gender", "courses"]
        widgets = {"courses": forms.CheckboxSelectMultiple}


class CourseForm(forms.ModelForm):
    class Meta:
        model = Course
        fields = ["name", "description"]
