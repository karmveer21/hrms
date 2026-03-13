# ============================================================
# views.py — The actual logic that handles each API request
#
# Each class handles one URL endpoint.
# get()    → handles GET requests  (fetch/read data)
# post()   → handles POST requests (create new data)
# delete() → handles DELETE requests (remove data)
# put()    → handles PUT requests  (update existing data)
# ============================================================

import datetime
from rest_framework import status
from rest_framework.response import Response
from rest_framework.views import APIView
from django.db.models import Count
from django.shortcuts import get_object_or_404
from .models import Employee, Attendance
from .serializers import EmployeeSerializer, EmployeeDetailSerializer, AttendanceSerializer


# ── Helper: a standard "success" response ─────────────────────
# Instead of writing Response(...) every time,
# we have this helper that always returns a consistent format:
# { success: true, message: "...", data: {...} }
def success_response(data=None, message="Success", status_code=status.HTTP_200_OK):
    return Response(
        {'success': True, 'message': message, 'data': data},
        status=status_code
    )


# ── Helper: a standard "error" response ──────────────────────
def error_response(message, errors=None, status_code=status.HTTP_400_BAD_REQUEST):
    return Response(
        {'success': False, 'message': message, 'errors': errors},
        status=status_code
    )


# =============================================================
# EMPLOYEE VIEWS
# =============================================================

class EmployeeListCreateView(APIView):
    """
    GET  /api/employees/  → returns list of all employees
    POST /api/employees/  → creates a new employee
    """

    def get(self, request):
        # Fetch all employees from the database (newest first)
        employees  = Employee.objects.all()
        serializer = EmployeeSerializer(employees, many=True)
        return success_response(
            data=serializer.data,
            message=f"Found {len(serializer.data)} employees."
        )

    def post(self, request):
        # Try to create a new employee from the JSON data sent in the request
        serializer = EmployeeSerializer(data=request.data)

        if serializer.is_valid():
            # Data passed all validation checks — save to database
            employee = serializer.save()
            return success_response(
                data=EmployeeSerializer(employee).data,
                message="Employee created successfully.",
                status_code=status.HTTP_201_CREATED   # 201 = "Created"
            )

        # Validation failed — return the error messages
        return error_response(
            message="Please fix the errors below.",
            errors=serializer.errors
        )


class EmployeeDetailView(APIView):
    """
    GET    /api/employees/<id>/  → returns one employee with their attendance
    DELETE /api/employees/<id>/  → deletes one employee
    """

    def get(self, request, pk):
        # pk = the employee's database ID (e.g. /api/employees/3/)
        # get_object_or_404 automatically returns a 404 error if not found
        employee   = get_object_or_404(Employee, pk=pk)
        serializer = EmployeeDetailSerializer(employee)
        return success_response(data=serializer.data)

    def delete(self, request, pk):
        employee = get_object_or_404(Employee, pk=pk)
        name     = employee.full_name   # save name before deleting
        employee.delete()              # this also deletes all attendance records (CASCADE)
        return success_response(message=f"Employee '{name}' has been deleted.")


# =============================================================
# ATTENDANCE VIEWS
# =============================================================

class AttendanceListCreateView(APIView):
    """
    GET  /api/attendance/           → returns all attendance records
    GET  /api/attendance/?date=...  → filter by date
    GET  /api/attendance/?employee_id=... → filter by employee
    POST /api/attendance/           → mark new attendance
    """

    def get(self, request):
        # Start with all attendance records
        records = Attendance.objects.select_related('employee').all()

        # If the request includes a filter, apply it
        # e.g. GET /api/attendance/?employee_id=2
        employee_id = request.query_params.get('employee_id')
        date        = request.query_params.get('date')

        if employee_id:
            records = records.filter(employee_id=employee_id)
        if date:
            records = records.filter(date=date)

        serializer = AttendanceSerializer(records, many=True)
        return success_response(
            data=serializer.data,
            message=f"Found {len(serializer.data)} attendance records."
        )

    def post(self, request):
        # Mark attendance for an employee
        serializer = AttendanceSerializer(data=request.data)

        if serializer.is_valid():
            record = serializer.save()
            return success_response(
                data=AttendanceSerializer(record).data,
                message="Attendance marked successfully.",
                status_code=status.HTTP_201_CREATED
            )

        return error_response(
            message="Could not mark attendance. Please check the details.",
            errors=serializer.errors
        )


class AttendanceDetailView(APIView):
    """
    PUT    /api/attendance/<id>/  → update an attendance record
    DELETE /api/attendance/<id>/  → delete an attendance record
    """

    def put(self, request, pk):
        record     = get_object_or_404(Attendance, pk=pk)
        # partial=True means we only update the fields provided
        serializer = AttendanceSerializer(record, data=request.data, partial=True)

        if serializer.is_valid():
            serializer.save()
            return success_response(data=serializer.data, message="Attendance updated.")

        return error_response(message="Could not update attendance.", errors=serializer.errors)

    def delete(self, request, pk):
        record = get_object_or_404(Attendance, pk=pk)
        record.delete()
        return success_response(message="Attendance record deleted.")


# =============================================================
# DASHBOARD VIEW
# =============================================================

class DashboardView(APIView):
    """
    GET /api/dashboard/
    Returns summary numbers for the dashboard page:
    - total employees
    - how many are present today
    - how many are absent today
    - employee count per department
    """

    def get(self, request):
        today = datetime.date.today()

        # Count all employees
        total_employees = Employee.objects.count()

        # Count employees per department
        # e.g. [{'department': 'Engineering', 'count': 5}, ...]
        dept_counts = list(
            Employee.objects
            .values('department')
            .annotate(count=Count('id'))
            .order_by('-count')   # most populated department first
        )

        # Count how many attendance records for today are 'Present'
        present_today = Attendance.objects.filter(date=today, status='Present').count()

        # Count how many attendance records for today are 'Absent'
        absent_today = Attendance.objects.filter(date=today, status='Absent').count()

        return success_response(data={
            'total_employees':      total_employees,
            'total_present_today':  present_today,
            'total_absent_today':   absent_today,
            'department_breakdown': dept_counts,
        })
