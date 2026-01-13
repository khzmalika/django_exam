from django.db import models
from django.contrib.auth.models import User
from courses.models import Course

class Review(models.Model):
    rating = models.IntegerField("Рейтинг", choices=[(i, str(i)) for i in range(1, 6)])
    comment = models.TextField("Комментарий")
    user = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Пользователь")
    course = models.ForeignKey(Course, on_delete=models.CASCADE, verbose_name="Курс", related_name='reviews')

    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField("Дата обновления", auto_now=True)
    
    def __str__(self):
        return f"Отзыв {self.user.username} на {self.course.title}"
    
    class Meta:
        verbose_name = "Отзыв"
        verbose_name_plural = "Отзывы"