from rest_framework import serializers
from .models import Employee
import re


class EmployeeSerializer(serializers.ModelSerializer):
    class Meta:
        model = Employee
        fields = '__all__'

    def validate_email(self, value):
        """
        Validate that email domain is from the company domain (@company.com)
        """
        if not value.endswith('@company.com'):
            raise serializers.ValidationError("Email must be from the company domain (@company.com)")
        return value

    def validate_salary(self, value):
        """
        Validate that salary is positive
        """
        if value <= 0:
            raise serializers.ValidationError("Salary must be positive")
        return value

    def validate_emp_id(self, value):
        """
        Validate that emp_id follows the format "EMP" followed by numbers
        """
        pattern = r'^EMP\d+$'
        if not re.match(pattern, value):
            raise serializers.ValidationError("Employee ID must follow the format 'EMP' followed by numbers (e.g., EMP001)")
        return value
