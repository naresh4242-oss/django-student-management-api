from rest_framework import serializers
from .models import Student,Department
from django.contrib.auth.models import User

class DepartmentSerializer(serializers.ModelSerializer):
    class Meta:
        model = Department
        fields = '__all__'
class StudentSerializer(serializers.ModelSerializer):
    department=serializers.SlugRelatedField(queryset=Department.objects.all(),slug_field='name')
    department_details=DepartmentSerializer(source='department',read_only=True)
    class Meta:
        model = Student
        fields = ["name","age","department_details","department","user","created_at",]
        read_only_fields = ("user","created_at")
    def validate_age(self,value):
            if value < 18:
                raise serializers.ValidationError('Age must be greater than or equal to 18')
            return value