from django.db import models


class Employee(models.Model):
    emp_id = models.CharField(max_length=10, unique=True, help_text="Employee ID (e.g., EMP001)")
    name = models.CharField(max_length=100)
    email = models.EmailField(unique=True)
    designation = models.CharField(max_length=100, help_text="e.g., Software Engineer, Manager, Designer")
    department = models.CharField(max_length=100, help_text="e.g., IT, HR, Sales")
    salary = models.DecimalField(max_digits=10, decimal_places=2)
    date_joined = models.DateField()
    is_active = models.BooleanField(default=True)

    class Meta:
        ordering = ['emp_id']

    def __str__(self):
        return f"{self.emp_id} - {self.name}"
