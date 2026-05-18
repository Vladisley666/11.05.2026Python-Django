from django.db import models

class Restaurant(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва")
    specialization = models.CharField(max_length=100, verbose_name="Спеціалізація")
    address = models.TextField(verbose_name="Адреса")
    website = models.URLField(blank=True, null=True, verbose_name="Вебсайт")
    phone = models.CharField(max_length=20, verbose_name="Контактний телефон")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Ресторан"
        verbose_name_plural = "Ресторани"
        ordering = ['name']