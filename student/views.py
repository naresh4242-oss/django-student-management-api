from django.shortcuts import render
from rest_framework.filters import OrderingFilter, SearchFilter
from django_filters.rest_framework import DjangoFilterBackend
from student.serializers import DepartmentSerializer
from django.contrib.auth.models import User
from .pagination import StudentPagination
from .permissions import IsAdminOrReadOnly
from .models import Student,Department
from .serializers import StudentSerializer
from rest_framework.permissions import IsAuthenticated, IsAdminUser, IsAuthenticatedOrReadOnly, AllowAny
from rest_framework.generics import ListCreateAPIView,ListAPIView,RetrieveUpdateDestroyAPIView
class StudentList(ListCreateAPIView):
    serializer_class=StudentSerializer
    permission_classes=(IsAuthenticated,)
    pagination_class=StudentPagination
    filter_backends=[OrderingFilter,SearchFilter,DjangoFilterBackend]
    search_fields=['name','email','created_at']
    filterset_fields=['name','department__name']
    ordering_fields=['name','age']
    def get_queryset(self):
        return Student.objects.filter(user=self.request.user).select_related('department')
    def perform_create(self,serializer):
        serializer.save(user=self.request.user)

class StudentDetail(RetrieveUpdateDestroyAPIView):
    serializer_class=StudentSerializer
    permission_classes=(IsAdminUser,)
    def get_queryset(self):
        return Student.objects.filter(user=self.request.user)
class DepartmentList(ListCreateAPIView):
    queryset=Department.objects.all()
    serializer_class=DepartmentSerializer
    permission_classes=(IsAdminUser,)
class DepartmentDetail(RetrieveUpdateDestroyAPIView):
    queryset=Department.objects.all()
    serializer_class=DepartmentSerializer
    permission_classes=(IsAdminOrReadOnly,)
class Students(ListAPIView):
    pagination_class = StudentPagination
    filter_backends = [OrderingFilter, SearchFilter, DjangoFilterBackend]
    search_fields = ['name', 'email', 'created_at']
    filterset_fields = ['name', 'department__name']
    ordering_fields = ['name', 'age']
    queryset=Student.objects.all()
    serializer_class=StudentSerializer
    permission_classes=(AllowAny,)

# Create your views here.
