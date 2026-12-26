from django.contrib import admin
from .models import Student,Department
admin.site.register(Student)
admin.site.register(Department)
class StudentList(admin.ModelAdmin):
    list_display = ('name','department')


# Register your models here.
