"""
The `urlpatterns` list routes URLs to views.
"""
from django.contrib import admin
import courses.views as course_views
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from courses.views import CourseViewSet, StudentViewSet, EnrollmentViewSet


router = DefaultRouter()
router.register("courses", CourseViewSet)
router.register("students", StudentViewSet)
router.register("enrollments", EnrollmentViewSet)
urlpatterns = [
    path('admin/', admin.site.urls),
    path('api/hello/',course_views.hello_view),
    path("", include(router.urls)), #Added the hello view to the urls
]






