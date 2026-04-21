from django.shortcuts import render
from rest_framework import viewsets
from .models import Company,Employee,Product
from .serializers import CompanySerializers,EmployeeSerializers,ProductSerializers

class CompanyViewSet(viewsets.ModelViewSet):
    queryset = Company.objects.all()
    serializer_class = CompanySerializers


class EmployeeViewSet(viewsets.ModelViewSet):
    queryset = Employee.objects.all()
    serializers_class=EmployeeSerializers

class ProductViewSet(viewsets.ModelViewSet):
    queryset = Product.objects.all()
    serializer_class = ProductSerializers

def api(request):
    return render(request,"api.html")

