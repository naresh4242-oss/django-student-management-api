from django.urls import path
from rest_framework_simplejwt.views import (TokenRefreshView,TokenObtainPairView)
from .views import DepartmentList,StudentList,StudentDetail,Students,DepartmentDetail

urlpatterns = [
    path('token/', TokenObtainPairView.as_view()),
    path('token/refresh/', TokenRefreshView.as_view()),
    path('studentlist/', StudentList.as_view()),
    path('studentdetails/<int:pk>/', StudentDetail.as_view()),
    path('departmentlist/', DepartmentList.as_view()),
    path('students/', Students.as_view()),
    path('departmentdetails/<int:pk>/', DepartmentDetail.as_view()),

]