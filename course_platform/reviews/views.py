from django.shortcuts import get_object_or_404 
from django.views.generic import CreateView, ListView
from django.contrib.auth.mixins import LoginRequiredMixin
from django.urls import reverse_lazy
from .models import Review
from courses.models import Course

class ReviewCreateView(LoginRequiredMixin, CreateView):
    model = Review
    template_name = 'reviews/review_form.html'
    
    fields = [] 
    
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        course_id = self.kwargs['course_id']
        context['course'] = get_object_or_404(Course, id=course_id)
        return context
    
    def form_valid(self, form):
        course_id = self.kwargs['course_id']
        course = get_object_or_404(Course, id=course_id)
        
        form.instance.course = course
        form.instance.user = self.request.user
        form.instance.rating = self.request.POST.get('rating')
        form.instance.comment = self.request.POST.get('comment')
        
        return super().form_valid(form)
    
    def get_success_url(self):
        return reverse_lazy('course_list')

class ReviewListView(ListView):
    model = Review
    template_name = 'reviews/review_list.html'
    context_object_name = 'reviews'
    paginate_by = 10
    
    def get_queryset(self):
        course_id = self.kwargs['course_id']
        return Review.objects.filter(course_id=course_id)