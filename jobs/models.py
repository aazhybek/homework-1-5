from django.db import models

#категория работ для модели Job
class Category(models.Model):
    name = models.CharField(max_length=100, verbose_name="Название категории")

    def __str__(self):
        return self.name

class Job(models.Model):
    title = models.CharField(max_length=200, verbose_name="Название заказа")
    description = models.TextField(verbose_name="Описание")
    price = models.DecimalField(max_digits=10, decimal_places=2, verbose_name="Цена")
    # Поле для фото (может быть пустым)
    image = models.ImageField(upload_to='jobs_photos/', blank=True, null=True, verbose_name="Фото")
    # Связь OneToMany (Один ко многим): У одной категории много заказов
    category = models.ForeignKey(Category, on_delete=models.CASCADE, related_name='jobs', verbose_name="Категория", null=True)
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return self.title