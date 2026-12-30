from django.test import TestCase

from .models import Course, Student


class RecordsTests(TestCase):
    def test_pages_open(self):
        for url in ["/", "/students/", "/students/add/", "/courses/", "/contact/"]:
            self.assertEqual(self.client.get(url).status_code, 200, url)

    def test_add_edit_search_delete(self):
        course = Course.objects.get(name="Python")
        data = {"name": "Asha", "age": 20, "courses": [course.id]}
        self.client.post("/students/add/", data)
        student = Student.objects.get(name="Asha")
        self.assertIn(course, student.courses.all())
        self.client.post(f"/students/{student.id}/edit/", {**data, "age": 21})
        self.assertContains(self.client.get("/students/?q=ash"), "Asha")
        self.client.post(f"/students/{student.id}/delete/")
        self.assertFalse(Student.objects.filter(id=student.id).exists())
