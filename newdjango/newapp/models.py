from django.db import models

class ModelBase(models.Model):
  name= models.CharField(max_length=10)
  age=models.IntegerField()
  email= models.EmailField()
  location = models.CharField(max_length=100)
  
  def __str__(self):
    return f"{self.name} and age is {self.age}"


