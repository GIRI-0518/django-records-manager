"""Copies the old console app's data.json into the database."""
import json

from django.conf import settings
from django.db import migrations

WEB_COURSES = {
    "Computer Science": "Programming, DSA and Software Development.",
    "Data Science": "Python, Statistics and Machine Learning.",
    "Information Technology": "Networking, Database and Web Development.",
    "Electronics": "Circuits and Digital Electronics.",
}


def load(apps, schema_editor):
    Student = apps.get_model("records", "Student")
    Course = apps.get_model("records", "Course")
    path = settings.BASE_DIR / "data.json"
    data = json.loads(path.read_text(encoding="utf-8")) if path.exists() else {}
    for c in data.get("courses", []):
        Course.objects.create(id=c["id"], name=c["name"])
    for s in data.get("students", []):
        student = Student.objects.create(id=s["id"], name=s["name"], age=s["age"])
        student.courses.set(Course.objects.filter(name__in=s.get("courses", [])))
    for name, description in WEB_COURSES.items():
        Course.objects.get_or_create(name=name, defaults={"description": description})


class Migration(migrations.Migration):
    dependencies = [("records", "0001_initial")]
    operations = [migrations.RunPython(load, migrations.RunPython.noop)]
