from django.urls import path
from . import views

urlpatterns = [
    path('course/<int:course_id>/lesson/new/', views.LessonCreateView.as_view(), name='lesson_create'),
]