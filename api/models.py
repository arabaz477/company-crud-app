from django.db import models



class Company(models.Model):
    Name = models.CharField(max_length=100)
    GstNumber = models.IntegerField()
    C_location = models.CharField(max_length=100)
    Type_of_the_Company = models.TextField(max_length=200)
    C_email = models.EmailField()
    C_contact = models.IntegerField()

    def __str__(self):
       return self.Name

class Employee(models.Model):
    Name=models.CharField(max_length=100)
    Technology=models.CharField(max_length=200)
    Email=models.EmailField()
    Contact=models.IntegerField()
    Dob=models.DateTimeField()
    Salary=models.IntegerField()
    city=models.TextField(max_length=100)

    def __str__(self):
        return self.Technology

class Product(models.Model):
    name=models.CharField(max_length=100)
    weight=models.ImageField(upload_to='img')
    Brand=models.CharField(max_length=50)
    Quality=models.CharField(max_length=50)
    price= models.CharField(max_length=100)

    def __str__(self):
        return self.name







