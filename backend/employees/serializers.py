# ============================================================
# serializers.py — Converts data between Python and JSON
# Also validates incoming data before saving to the database
#
# Think of a serializer like a "form validator":
# - It checks that required fields are present
# - It checks that email format is valid
# - It checks for duplicate entries
# - It converts Python objects → JSON (for API responses)
# - It converts JSON → Python objects (for saving to DB)
# ============================================================

from rest_framework import serializers
from .models import Employee, Attendance
import re  # for email pattern matching


class AttendanceSerializer(serializers.ModelSerializer):
    """
    Handles converting Attendance records to/from JSON.
    Also adds the employee's name and ID code to the response
    so the frontend doesn't have to make extra API calls.
    """

    # These are extra read-only fields — not stored in Attendance table
    # but fetched from the related Employee record
    employee_name    = serializers.CharField(source='employee.full_name', read_only=True)
    employee_id_code = serializers.CharField(source='employee.employee_id', read_only=True)

    class Meta:
        model  = Attendance
        fields = ['id', 'employee', 'employee_name', 'employee_id_code', 'date', 'status', 'created_at']
        read_only_fields = ['id', 'created_at']  # these are set automatically

    def validate_status(self, value):
        # Make sure status is only 'Present' or 'Absent'
        if value not in ['Present', 'Absent']:
            raise serializers.ValidationError("Status must be 'Present' or 'Absent'.")
        return value

    def validate(self, data):
        # Check if this employee already has attendance for this date
        # We don't want duplicate entries for the same day
        employee = data.get('employee')
        date     = data.get('date')

        existing = Attendance.objects.filter(employee=employee, date=date)

        # If we're updating an existing record, exclude it from the check
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)

        if existing.exists():
            raise serializers.ValidationError(
                {'date': f"Attendance for this employee on {date} already exists."}
            )
        return data


class EmployeeSerializer(serializers.ModelSerializer):
    """
    Handles converting Employee records to/from JSON.
    Validates that email is properly formatted and unique,
    and that employee_id is unique.
    """

    # These are computed values — not stored directly in the DB
    # but calculated from the attendance records
    total_present    = serializers.IntegerField(read_only=True)
    total_absent     = serializers.IntegerField(read_only=True)
    attendance_count = serializers.SerializerMethodField()

    class Meta:
        model  = Employee
        fields = [
            'id', 'employee_id', 'full_name', 'email', 'department',
            'total_present', 'total_absent', 'attendance_count',
            'created_at', 'updated_at'
        ]
        read_only_fields = ['id', 'created_at', 'updated_at']

    def get_attendance_count(self, obj):
        # Returns the total number of attendance records for this employee
        return obj.attendance_set.count()

    def validate_email(self, value):
        # Check that the email looks like a real email address
        pattern = r'^[a-zA-Z0-9._%+\-]+@[a-zA-Z0-9.\-]+\.[a-zA-Z]{2,}$'
        if not re.match(pattern, value):
            raise serializers.ValidationError("Enter a valid email address.")

        # Check that no other employee already has this email
        existing = Employee.objects.filter(email=value)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError("An employee with this email already exists.")

        return value

    def validate_employee_id(self, value):
        # Check that no other employee already has this ID
        existing = Employee.objects.filter(employee_id=value)
        if self.instance:
            existing = existing.exclude(pk=self.instance.pk)
        if existing.exists():
            raise serializers.ValidationError("An employee with this ID already exists.")
        return value

    def validate_full_name(self, value):
        # Name must be at least 2 characters long
        if len(value.strip()) < 2:
            raise serializers.ValidationError("Full name must be at least 2 characters.")
        return value.strip()  # remove extra spaces from start and end


class EmployeeDetailSerializer(EmployeeSerializer):
    """
    Like EmployeeSerializer but also includes the full list
    of attendance records. Used when viewing a single employee.
    """
    attendance_records = AttendanceSerializer(source='attendance_set', many=True, read_only=True)

    class Meta(EmployeeSerializer.Meta):
        fields = EmployeeSerializer.Meta.fields + ['attendance_records']
