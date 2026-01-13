from django.db import models
from courses.models import Course

class Lesson(models.Model):
    title = models.CharField("Название урока", max_length=200)
    description = models.TextField("Описание урока")
    text = models.TextField("Текст урока")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="Курс", related_name='lessons')

    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField("Дата обновления", auto_now=True)
    
    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Урок"
        verbose_name_plural = "Уроки"

