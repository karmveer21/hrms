# ============================================================
# models.py — Defines what data we store in the database
# Each class here = one table in PostgreSQL
# Each field = one column in that table
# ============================================================

from django.db import models


class Employee(models.Model):
    """
    Stores all information about one employee.
    This creates an 'employees_employee' table in PostgreSQL.
    """

    # List of allowed department names
    DEPARTMENT_CHOICES = [
        ('Engineering', 'Engineering'),
        ('Marketing', 'Marketing'),
        ('Sales', 'Sales'),
        ('HR', 'HR'),
        ('Finance', 'Finance'),
        ('Operations', 'Operations'),
        ('Design', 'Design'),
        ('Legal', 'Legal'),
        ('Other', 'Other'),
    ]

    # unique=True means no two employees can have the same employee_id
    employee_id = models.CharField(max_length=20, unique=True)

    full_name   = models.CharField(max_length=150)

    # EmailField validates email format automatically
    # unique=True means no two employees can share an email
    email       = models.EmailField(unique=True)

    # choices= restricts values to only the options listed above
    department  = models.CharField(max_length=50, choices=DEPARTMENT_CHOICES)

    # auto_now_add=True fills this in automatically when the record is created
    created_at  = models.DateTimeField(auto_now_add=True)

    # auto_now=True updates this automatically every time the record is saved
    updated_at  = models.DateTimeField(auto_now=True)

    class Meta:
        ordering = ['-created_at']  # newest employees appear first

    def __str__(self):
        # This is what shows up in Django admin and debug output
        return f"{self.employee_id} - {self.full_name}"

    @property
    def total_present(self):
        # Count how many times this employee was marked 'Present'
        return self.attendance_set.filter(status='Present').count()

    @property
    def total_absent(self):
        # Count how many times this employee was marked 'Absent'
        return self.attendance_set.filter(status='Absent').count()


class Attendance(models.Model):
    """
    Records one attendance entry for one employee on one day.
    This creates an 'employees_attendance' table in PostgreSQL.
    """

    STATUS_CHOICES = [
        ('Present', 'Present'),
        ('Absent', 'Absent'),
    ]

    # ForeignKey links each attendance record to one employee
    # on_delete=CASCADE means: if the employee is deleted,
    # all their attendance records are deleted too
    employee = models.ForeignKey(
        Employee,
        on_delete=models.CASCADE,
        related_name='attendance_set'  # lets us do employee.attendance_set.all()
    )

    date   = models.DateField()
    status = models.CharField(max_length=10, choices=STATUS_CHOICES)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['-date']  # most recent dates appear first
        # This prevents marking the same employee twice on the same day
        unique_together = ['employee', 'date']

    def __str__(self):
        return f"{self.employee.full_name} — {self.date} — {self.status}"
