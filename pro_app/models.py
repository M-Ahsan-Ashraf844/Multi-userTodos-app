from django.db import models
from django.contrib.auth.models import User
# Create your models here.
class task(models.Model):
    title=models.CharField(max_length=30)
    author=models.ForeignKey(User,on_delete=models.CASCADE , name='author')
    priority=models.IntegerField()
