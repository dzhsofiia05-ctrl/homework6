from django.db import models

# Create your models here.
class myInfo(models.Model):
 name = models.CharField(max_length=20)
 photo = models.ImageField(upload_to='myInfo/', verbose_name='Фото')
 profession = models.CharField(max_length=40, verbose_name='Профессия')
 age = models.IntegerField(verbose_name='возраст')
 
class Meta:
    verbose_name = 'Информация'
    verbose_name_plural = 'Информация'