from django.urls import path
from . import views

urlpatterns = [
    path('course/<int:course_id>/review/new/', views.ReviewCreateView.as_view(), name='review_create'),
    path('course/<int:course_id>/reviews/', views.ReviewListView.as_view(), name='review_list'),
]