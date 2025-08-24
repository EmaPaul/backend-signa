from django.db import models

# Create your models here.
class Marca(models.Model):
    nombre_marca =  models.CharField(max_length=200)
    descripcion = models.TextField(blank=True)
    titular = models.CharField(max_length=500)
    estado = models.BooleanField(default=True)

    def __str__(self):
        return self.nombre_marca
