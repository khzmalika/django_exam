from django.db import models

from django.contrib.auth.models import User

class Course(models.Model):
    title = models.CharField("Название курса", max_length=200)
    description = models.TextField("Описание курса")
    start_date = models.DateField("Дата начала")
    end_date = models.DateField("Дата окончания")
    logo = models.ImageField("Логотип", upload_to='course_logos/', blank=True, null=True)
    created_by = models.ForeignKey(User, on_delete=models.CASCADE, verbose_name="Создатель")

    created_at = models.DateTimeField("Дата создания", auto_now_add=True)
    updated_at = models.DateTimeField("Дата обновления", auto_now=True)

    def __str__(self):
        return self.title
    
    class Meta:
        verbose_name = "Курс"
        verbose_name_plural = "Курсы"
