from django.db import models
from django.contrib.auth.models import User
from django.utils import timezone
class Department(models.Model):
    name = models.CharField(max_length=100)
    def __str__(self):
        return self.name

class Student(models.Model):
    name=models.CharField(max_length=100)
    age=models.IntegerField()
    created_at=models.DateTimeField(default=timezone.now)
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    department=models.ForeignKey(Department,on_delete=models.CASCADE)
    def __str__(self):
        return self.name

