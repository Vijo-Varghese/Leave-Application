from django.db import models
from django.contrib.auth.models import User

# Create your models here.


class Student(models.Model):
    def __str__(self):
        return self.name
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100,null=True,blank=True)
    classname=models.CharField(max_length=100,null=True,blank=True)
    username=models.EmailField(null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    photo=models.ImageField(upload_to='media',null=True,blank=True)


class Todolist(models.Model):
    def __str__(self):
        return self.task
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    task=models.CharField(max_length=100,null=True,blank=True)
    due=models.DateField(null=True,blank=True)
    completed=models.CharField(default='pending',max_length=100,null=True,blank=True)



class Leave_application(models.Model):
    def __str__(self):
        return self.student.name
    student=models.ForeignKey(Student,on_delete=models.CASCADE)
    date=models.DateField(null=True,blank=True)
    reason=models.CharField(max_length=100,null=True,blank=True)
    approve=models.CharField(max_length=100,default='pending',null=True,blank=True)




class Staff(models.Model):
    def __str__(self):
        return self.name
    user=models.ForeignKey(User,on_delete=models.CASCADE)
    name=models.CharField(max_length=100,null=True,blank=True)
    username=models.EmailField(null=True,blank=True)
    password=models.CharField(max_length=100,null=True,blank=True)
    status=models.CharField(default='pending',max_length=100,null=True,blank=True)


