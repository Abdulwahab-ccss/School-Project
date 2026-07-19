from django.db import models

class Course(models.Model):
    course_name = models.CharField(max_length=50)
    course_number = models.IntegerField(help_text="Course Number represents the Course ID")

    def __str__(self):
        return self.course_name
