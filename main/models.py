
from django.db import models
from django.db.models import ForeignKey


class Student(models.Model):
    ism = models.CharField(max_length=150)
    yosh = models.SmallIntegerField()
    kurs = models.SmallIntegerField()

    def __str__(self):
        return self.ism

class Reja(models.Model):
    sarlavha = models.IntegerField()
    batafsil = models.TextField()
    bajarildi = models.BooleanField()
    student = ForeignKey(Student, on_delete=models.CASCADE)

    def __str__(self):
        return self.student.ism
