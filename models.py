from django.db import models

class Country(models.Model):
    name = models.CharField(max_length=100, verbose_name="Назва країни")
    capital = models.CharField(max_length=100, verbose_name="Столиця")
    population = models.BigIntegerField(verbose_name="Кількість населення")
    area = models.FloatField(verbose_name="Площа (км²)")
    continent = models.CharField(max_length=50, verbose_name="Континент")

    def __str__(self):
        return self.name

    class Meta:
        verbose_name = "Країна"
        verbose_name_plural = "Країни"
        ordering = ['name']