"""
PART 5, 6, 7: ViewSets with Pagination and Filtering
Complete implementation using ModelViewSet with custom filtering
"""
from rest_framework import viewsets
from rest_framework.pagination import PageNumberPagination, LimitOffsetPagination
from django_filters import rest_framework as filters
from .models import Employee
from .serializers import EmployeeSerializer


# Custom Pagination Classes
class EmployeePageNumberPagination(PageNumberPagination):
    """
    Page number based pagination
    Usage: /api/employees/?page=1
    """
    page_size = 10
    page_size_query_param = 'page_size'
    max_page_size = 100


class EmployeeLimitOffsetPagination(LimitOffsetPagination):
    """
    Limit-Offset based pagination
    Usage: /api/employees/?limit=5&offset=10
    """
    default_limit = 10
    max_limit = 100


# Custom Filter Class
class EmployeeFilter(filters.FilterSet):
    """
    Custom filter for Employee model supporting:
    - Designation exact match
    - Name contains search
    - emp_id range (min and max)
    - Salary range (min and max)
    """
    designation = filters.CharFilter(field_name='designation', lookup_expr='iexact')
    name = filters.CharFilter(field_name='name', lookup_expr='icontains')
    emp_id_min = filters.CharFilter(field_name='emp_id', lookup_expr='gte')
    emp_id_max = filters.CharFilter(field_name='emp_id', lookup_expr='lte')
    salary_min = filters.NumberFilter(field_name='salary', lookup_expr='gte')
    salary_max = filters.NumberFilter(field_name='salary', lookup_expr='lte')

    class Meta:
        model = Employee
        fields = ['designation', 'name', 'emp_id_min', 'emp_id_max', 'salary_min', 'salary_max']


class EmployeeViewSet(viewsets.ModelViewSet):
    """
    ViewSet for Employee CRUD operations with filtering and pagination.
    
    Provides:
    - list: GET /api/employees/
    - create: POST /api/employees/
    - retrieve: GET /api/employees/{id}/
    - update: PUT /api/employees/{id}/
    - partial_update: PATCH /api/employees/{id}/
    - destroy: DELETE /api/employees/{id}/
    
    Filtering Examples:
    - By designation: /api/employees/?designation=Software Engineer
    - By name (contains): /api/employees/?name=John
    - By emp_id range: /api/employees/?emp_id_min=EMP002&emp_id_max=EMP006
    - By salary range: /api/employees/?salary_min=50000&salary_max=100000
    
    Pagination Examples:
    - Page number: /api/employees/?page=1
    - Limit-offset: /api/employees/?limit=5&offset=10
    """
    queryset = Employee.objects.all()
    serializer_class = EmployeeSerializer
    filterset_class = EmployeeFilter
    
    # Default pagination (PageNumberPagination)
    pagination_class = EmployeePageNumberPagination
    
    # Uncomment below to use LimitOffsetPagination instead
    # pagination_class = EmployeeLimitOffsetPagination
