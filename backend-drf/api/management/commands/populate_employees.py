from django.core.management.base import BaseCommand
from api.models import Employee
from datetime import date, timedelta
from decimal import Decimal


class Command(BaseCommand):
    help = 'Populate database with 30 sample employee records'

    def handle(self, *args, **kwargs):
        # Clear existing employees
        Employee.objects.all().delete()
        self.stdout.write(self.style.WARNING('Cleared existing employee records'))

        # Sample data
        employees_data = [
            # IT Department - Software Engineers
            {'emp_id': 'EMP001', 'name': 'John Doe', 'email': 'john.doe@company.com', 'designation': 'Software Engineer', 'department': 'IT', 'salary': Decimal('75000.00'), 'date_joined': date(2022, 1, 15)},
            {'emp_id': 'EMP002', 'name': 'Johnny Smith', 'email': 'johnny.smith@company.com', 'designation': 'Software Engineer', 'department': 'IT', 'salary': Decimal('72000.00'), 'date_joined': date(2022, 2, 20)},
            {'emp_id': 'EMP003', 'name': 'John David', 'email': 'john.david@company.com', 'designation': 'Software Engineer', 'department': 'IT', 'salary': Decimal('78000.00'), 'date_joined': date(2022, 3, 10)},
            {'emp_id': 'EMP004', 'name': 'Sarah Johnson', 'email': 'sarah.johnson@company.com', 'designation': 'Software Engineer', 'department': 'IT', 'salary': Decimal('80000.00'), 'date_joined': date(2022, 4, 5)},
            {'emp_id': 'EMP005', 'name': 'Michael Brown', 'email': 'michael.brown@company.com', 'designation': 'Software Engineer', 'department': 'IT', 'salary': Decimal('76000.00'), 'date_joined': date(2022, 5, 12)},
            {'emp_id': 'EMP006', 'name': 'Emily Davis', 'email': 'emily.davis@company.com', 'designation': 'Senior Software Engineer', 'department': 'IT', 'salary': Decimal('95000.00'), 'date_joined': date(2021, 6, 18)},
            
            # IT Department - Other roles
            {'emp_id': 'EMP007', 'name': 'David Wilson', 'email': 'david.wilson@company.com', 'designation': 'Manager', 'department': 'IT', 'salary': Decimal('110000.00'), 'date_joined': date(2020, 7, 22)},
            {'emp_id': 'EMP008', 'name': 'Lisa Anderson', 'email': 'lisa.anderson@company.com', 'designation': 'Tech Lead', 'department': 'IT', 'salary': Decimal('105000.00'), 'date_joined': date(2021, 8, 30)},
            {'emp_id': 'EMP009', 'name': 'Robert Taylor', 'email': 'robert.taylor@company.com', 'designation': 'DevOps Engineer', 'department': 'IT', 'salary': Decimal('85000.00'), 'date_joined': date(2022, 9, 14)},
            {'emp_id': 'EMP010', 'name': 'Jennifer Martinez', 'email': 'jennifer.martinez@company.com', 'designation': 'QA Engineer', 'department': 'IT', 'salary': Decimal('70000.00'), 'date_joined': date(2022, 10, 25)},
            
            # Design Department
            {'emp_id': 'EMP011', 'name': 'Jessica Garcia', 'email': 'jessica.garcia@company.com', 'designation': 'Designer', 'department': 'Design', 'salary': Decimal('68000.00'), 'date_joined': date(2022, 11, 8)},
            {'emp_id': 'EMP012', 'name': 'Christopher Lee', 'email': 'christopher.lee@company.com', 'designation': 'Designer', 'department': 'Design', 'salary': Decimal('72000.00'), 'date_joined': date(2022, 12, 1)},
            {'emp_id': 'EMP013', 'name': 'Amanda White', 'email': 'amanda.white@company.com', 'designation': 'Senior Designer', 'department': 'Design', 'salary': Decimal('88000.00'), 'date_joined': date(2021, 1, 15)},
            {'emp_id': 'EMP014', 'name': 'Daniel Harris', 'email': 'daniel.harris@company.com', 'designation': 'UX Designer', 'department': 'Design', 'salary': Decimal('75000.00'), 'date_joined': date(2022, 2, 20)},
            
            # HR Department
            {'emp_id': 'EMP015', 'name': 'Michelle Clark', 'email': 'michelle.clark@company.com', 'designation': 'HR Manager', 'department': 'HR', 'salary': Decimal('95000.00'), 'date_joined': date(2020, 3, 10)},
            {'emp_id': 'EMP016', 'name': 'James Lewis', 'email': 'james.lewis@company.com', 'designation': 'HR Specialist', 'department': 'HR', 'salary': Decimal('62000.00'), 'date_joined': date(2022, 4, 5)},
            {'emp_id': 'EMP017', 'name': 'Patricia Walker', 'email': 'patricia.walker@company.com', 'designation': 'Recruiter', 'department': 'HR', 'salary': Decimal('58000.00'), 'date_joined': date(2022, 5, 12)},
            
            # Sales Department
            {'emp_id': 'EMP018', 'name': 'Richard Hall', 'email': 'richard.hall@company.com', 'designation': 'Sales Manager', 'department': 'Sales', 'salary': Decimal('100000.00'), 'date_joined': date(2021, 6, 18)},
            {'emp_id': 'EMP019', 'name': 'Linda Allen', 'email': 'linda.allen@company.com', 'designation': 'Sales Executive', 'department': 'Sales', 'salary': Decimal('55000.00'), 'date_joined': date(2022, 7, 22)},
            {'emp_id': 'EMP020', 'name': 'Thomas Young', 'email': 'thomas.young@company.com', 'designation': 'Sales Executive', 'department': 'Sales', 'salary': Decimal('52000.00'), 'date_joined': date(2022, 8, 30)},
            {'emp_id': 'EMP021', 'name': 'Barbara King', 'email': 'barbara.king@company.com', 'designation': 'Sales Executive', 'department': 'Sales', 'salary': Decimal('58000.00'), 'date_joined': date(2022, 9, 14)},
            
            # Marketing Department
            {'emp_id': 'EMP022', 'name': 'Steven Wright', 'email': 'steven.wright@company.com', 'designation': 'Marketing Manager', 'department': 'Marketing', 'salary': Decimal('98000.00'), 'date_joined': date(2021, 10, 25)},
            {'emp_id': 'EMP023', 'name': 'Nancy Lopez', 'email': 'nancy.lopez@company.com', 'designation': 'Content Writer', 'department': 'Marketing', 'salary': Decimal('48000.00'), 'date_joined': date(2022, 11, 8)},
            {'emp_id': 'EMP024', 'name': 'Kenneth Hill', 'email': 'kenneth.hill@company.com', 'designation': 'SEO Specialist', 'department': 'Marketing', 'salary': Decimal('62000.00'), 'date_joined': date(2022, 12, 1)},
            
            # Finance Department
            {'emp_id': 'EMP025', 'name': 'Karen Scott', 'email': 'karen.scott@company.com', 'designation': 'Financial Analyst', 'department': 'Finance', 'salary': Decimal('85000.00'), 'date_joined': date(2021, 1, 15)},
            {'emp_id': 'EMP026', 'name': 'Mark Green', 'email': 'mark.green@company.com', 'designation': 'Accountant', 'department': 'Finance', 'salary': Decimal('68000.00'), 'date_joined': date(2022, 2, 20)},
            {'emp_id': 'EMP027', 'name': 'Betty Adams', 'email': 'betty.adams@company.com', 'designation': 'Finance Manager', 'department': 'Finance', 'salary': Decimal('105000.00'), 'date_joined': date(2020, 3, 10)},
            
            # Additional employees
            {'emp_id': 'EMP028', 'name': 'Paul Baker', 'email': 'paul.baker@company.com', 'designation': 'Product Manager', 'department': 'Product', 'salary': Decimal('115000.00'), 'date_joined': date(2021, 4, 5)},
            {'emp_id': 'EMP029', 'name': 'Sandra Nelson', 'email': 'sandra.nelson@company.com', 'designation': 'Data Analyst', 'department': 'IT', 'salary': Decimal('78000.00'), 'date_joined': date(2022, 5, 12)},
            {'emp_id': 'EMP030', 'name': 'George Carter', 'email': 'george.carter@company.com', 'designation': 'Business Analyst', 'department': 'IT', 'salary': Decimal('82000.00'), 'date_joined': date(2022, 6, 18)},
        ]

        # Create employees
        created_count = 0
        for emp_data in employees_data:
            employee = Employee.objects.create(**emp_data)
            created_count += 1
            self.stdout.write(self.style.SUCCESS(f'Created: {employee.emp_id} - {employee.name}'))

        self.stdout.write(self.style.SUCCESS(f'\nSuccessfully created {created_count} employee records'))
