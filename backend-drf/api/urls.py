"""
URL Configuration for Employee Management API

This file includes URL patterns for all parts:
- Part 2: Class-Based Views
- Part 3: Mixins
- Part 4: Generic Views
- Part 5: ViewSets (Primary implementation)
"""
from django.urls import path, include
from rest_framework.routers import DefaultRouter
from .views import EmployeeViewSet
from .views_part2 import EmployeeListCreateAPIView, EmployeeDetailAPIView
from .views_part3 import EmployeeListCreateMixinView, EmployeeDetailMixinView
from .views_part4 import EmployeeListCreateGenericView, EmployeeDetailGenericView

# Router for ViewSet (Part 5 - Primary implementation)
router = DefaultRouter()
router.register(r'employees', EmployeeViewSet, basename='employee')

urlpatterns = [
    # Part 5: ViewSets (Primary implementation with filtering and pagination)
    path('', include(router.urls)),
    
    # Part 2: Class-Based Views
    path('part2/employees/', EmployeeListCreateAPIView.as_view(), name='part2-employee-list-create'),
    path('part2/employee/<int:pk>/', EmployeeDetailAPIView.as_view(), name='part2-employee-detail'),
    
    # Part 3: Mixins
    path('part3/employees/', EmployeeListCreateMixinView.as_view(), name='part3-employee-list-create'),
    path('part3/employee/<int:pk>/', EmployeeDetailMixinView.as_view(), name='part3-employee-detail'),
    
    # Part 4: Generic Views
    path('part4/employees/', EmployeeListCreateGenericView.as_view(), name='part4-employee-list-create'),
    path('part4/employee/<int:pk>/', EmployeeDetailGenericView.as_view(), name='part4-employee-detail'),
]
