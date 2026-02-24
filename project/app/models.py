from django.db import models

# Create your models here.

class Employee(models.Model):
    Name=models.CharField(max_length=40)
    Email=models.EmailField()
    Contact=models.BigIntegerField()
    Password=models.CharField(max_length=20)
    CPassword=models.CharField(max_length=20,null=True)
    Photo=models.ImageField(upload_to='image')
    Audio=models.FileField(upload_to='audio')
    Video=models.FileField(upload_to='video')
    Resume=models.FileField(upload_to='document')
    City=models.CharField(max_length=20)
    Qualification=models.CharField(max_length=20)
    Gender=models.CharField(max_length=20)

class Department(models.Model):
    dep_name=models.CharField(max_length=40)
    dep_desc=models.CharField(max_length=40)
    dep_head=models.CharField(max_length=40)    



class AddEmployee(models.Model):
    Name=models.CharField(max_length=50)
    Email=models.EmailField()
    Contact=models.BigIntegerField()
    Images=models.ImageField(upload_to='image')
    Code=models.CharField(max_length=20)
    Departments=models.CharField(max_length=20, null=True)

class Query(models.Model):
    Name=models.CharField(max_length=50)
    Email=models.EmailField()
    Emp_id=models.BigIntegerField()
    Dep=models.CharField(max_length=20)
    Query=models.CharField(max_length=20)
    Status=models.CharField(max_length=20)
