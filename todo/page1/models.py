from django.db import models

# Create your models here.

class My_model (models.Model):
    name = models.CharField(max_length=50)
    info = models.TextField()
    vaziat = models.BooleanField(default=False)
