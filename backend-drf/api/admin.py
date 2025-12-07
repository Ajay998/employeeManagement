from django.contrib import admin
from .models import Employee


@admin.register(Employee)
class EmployeeAdmin(admin.ModelAdmin):
    list_display = ['emp_id', 'name', 'email', 'designation', 'department', 'salary', 'date_joined', 'is_active']
    list_filter = ['is_active', 'department', 'designation']
    search_fields = ['emp_id', 'name', 'email']
