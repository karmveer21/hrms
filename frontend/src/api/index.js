// ============================================================
// api/index.js — All API call functions in one place
//
// Each function here talks to one specific backend endpoint.
// Components import these functions instead of writing
// fetch() / axios calls directly in the component.
//
// This keeps components clean and easy to read.
// ============================================================

import api from './client';

// ── Employee API calls ────────────────────────────────────────
export const employeeApi = {
  // GET /api/employees/ — fetch all employees
  getAll: () => api.get('/employees/'),

  // GET /api/employees/3/ — fetch one employee by database ID
  getById: (id) => api.get(`/employees/${id}/`),

  // POST /api/employees/ — create a new employee
  // data = { employee_id, full_name, email, department }
  create: (data) => api.post('/employees/', data),

  // DELETE /api/employees/3/ — delete employee with id=3
  delete: (id) => api.delete(`/employees/${id}/`),
};

// ── Attendance API calls ──────────────────────────────────────
export const attendanceApi = {
  // GET /api/attendance/ — fetch all records
  // params can include: { employee_id: 1, date: '2024-03-15' }
  getAll: (params) => api.get('/attendance/', { params }),

  // POST /api/attendance/ — mark attendance for an employee
  // data = { employee: 1, date: '2024-03-15', status: 'Present' }
  create: (data) => api.post('/attendance/', data),

  // PUT /api/attendance/5/ — update an existing attendance record
  update: (id, data) => api.put(`/attendance/${id}/`, data),

  // DELETE /api/attendance/5/ — delete one attendance record
  delete: (id) => api.delete(`/attendance/${id}/`),
};

// ── Dashboard API call ────────────────────────────────────────
export const dashboardApi = {
  // GET /api/dashboard/ — get summary numbers
  get: () => api.get('/dashboard/'),
};
