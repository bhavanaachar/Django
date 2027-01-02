from django.db import models

class Devices(models.Model):
    name = models.CharField(max_length=100)
    price = models.PositiveIntegerField()

    class Meta:
        ordering = ['name']
        verbose_name_plural = 'Devices'

    def __str__(self):
        return self.name
