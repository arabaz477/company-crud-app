from rest_framework import serializers
from .models import Company,Employee,Product

class CompanySerializers(serializers.ModelSerializer):
    class Meta:
        model=Company
        fields="__all__"

class EmployeeSerializers(serializers.ModelSerializer):
    class Meta:
        model=Employee
        fields="_all__"

class ProductSerializers(serializers.ModelSerializer):
    class Meta:
        model=Product
        fields="__all__"
