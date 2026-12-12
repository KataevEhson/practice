from django.db import models
from django.contrib.auth.models import User
from datetime import datetime


class Category(models.Model):
    name = models.CharField()
    created_at = models.DateField(default = datetime.now())

    def __str__(self):
        return self.name

class Vacansy(models.Model):
    category = models.ForeignKey(Category, on_delete= models.CASCADE)
    salary = models.IntegerField()
    title = models.CharField()
    description = models.TextField()
    company_name = models.CharField()

    def __str__(self):
        return self.title


class Aplication(models.Model):
    user = models.ForeignKey(User, on_delete=models.CASCADE)
    vacansy = models.ForeignKey(Vacansy, on_delete=models.CASCADE)
    description = models.TextField()
    status = models.BooleanField(default=False)

    def __str__(self):
        return self.description



