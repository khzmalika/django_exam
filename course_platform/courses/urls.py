from django.urls import path
from . import views

urlpatterns = [
    path('', views.CourseListView.as_view(), name='course_list'),
    path('new/', views.CourseCreateView.as_view(), name='course_create'),
    path('login/', views.login_view, name='login'),
]