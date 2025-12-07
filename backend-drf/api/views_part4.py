"""
PART 4: Generic Views
Using DRF's built-in Generic Views
"""
from rest_framework import generics
from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeListCreateGenericView(generics.ListCreateAPIView):
    """
    GET: List all employees
    POST: Create a new employee
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer


class EmployeeDetailGenericView(generics.RetrieveUpdateDestroyAPIView):
    """
    GET: Retrieve a single employee
    PUT: Update an employee
    DELETE: Delete an employee
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
