"""
PART 3: Mixins
Refactored implementation using DRF Mixins
"""
from rest_framework import mixins, generics
from .models import Employee
from .serializers import EmployeeSerializer


class EmployeeListCreateMixinView(mixins.ListModelMixin,
                                   mixins.CreateModelMixin,
                                   generics.GenericAPIView):
    """
    GET: List all employees using ListModelMixin
    POST: Create a new employee using CreateModelMixin
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self, request, *args, **kwargs):
        return self.list(request, *args, **kwargs)

    def post(self, request, *args, **kwargs):
        return self.create(request, *args, **kwargs)


class EmployeeDetailMixinView(mixins.RetrieveModelMixin,
                               mixins.UpdateModelMixin,
                               mixins.DestroyModelMixin,
                               generics.GenericAPIView):
    """
    GET: Retrieve a single employee using RetrieveModelMixin
    PUT: Update an employee using UpdateModelMixin
    DELETE: Delete an employee using DestroyModelMixin
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer

    def get(self, request, *args, **kwargs):
        return self.retrieve(request, *args, **kwargs)

    def put(self, request, *args, **kwargs):
        return self.update(request, *args, **kwargs)

    def delete(self, request, *args, **kwargs):
        return self.destroy(request, *args, **kwargs)
