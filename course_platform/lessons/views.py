from django.views.generic import CreateView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Lesson
from courses.models import Course


class LessonCreateView(LoginRequiredMixin, CreateView):
    model = Lesson
    fields = ['title', 'description', 'text']
    template_name = 'lessons/lesson_form.html'
    
    def form_valid(self, form):
        course_id = self.kwargs['course_id']
        form.instance.course = Course.objects.get(id=course_id)
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('course_list')