# ============================================================
# urls.py (employees app) — Maps URLs to view classes
#
# When someone visits /api/employees/, Django looks here
# to find which view class should handle the request.
# ============================================================

from django.urls import path
from . import views

urlpatterns = [

    # Dashboard summary — GET /api/dashboard/
    path('dashboard/', views.DashboardView.as_view(), name='dashboard'),

    # List all employees or create a new one
    # GET  /api/employees/  → list
    # POST /api/employees/  → create
    path('employees/', views.EmployeeListCreateView.as_view(), name='employee-list-create'),

    # View or delete a single employee by their ID
    # GET    /api/employees/1/  → view employee with id=1
    # DELETE /api/employees/1/  → delete employee with id=1
    path('employees/<int:pk>/', views.EmployeeDetailView.as_view(), name='employee-detail'),

    # List all attendance records or mark new attendance
    # GET  /api/attendance/  → list (supports ?date= and ?employee_id= filters)
    # POST /api/attendance/  → mark attendance
    path('attendance/', views.AttendanceListCreateView.as_view(), name='attendance-list-create'),

    # Update or delete a single attendance record
    # PUT    /api/attendance/1/  → update record with id=1
    # DELETE /api/attendance/1/  → delete record with id=1
    path('attendance/<int:pk>/', views.AttendanceDetailView.as_view(), name='attendance-detail'),
]
