// ============================================================
// MarkAttendanceModal.jsx — Form to mark attendance
//
// This component:
// 1. Shows a modal with employee selector, date, and status
// 2. Pre-fills today's date automatically
// 3. Sends data to the backend when submitted
//
// Props:
//   open      — show/hide the modal
//   onClose   — close the modal
//   onMark    — function to call with form data to mark attendance
//   employees — list of all employees (for the dropdown)
// ============================================================

import { useState, useEffect } from 'react';
import Modal from './Modal';

// Helper: returns today's date in YYYY-MM-DD format
// e.g. "2024-03-15"
const getTodayDate = () => new Date().toISOString().split('T')[0];

export default function MarkAttendanceModal({ open, onClose, onMark, employees }) {
  const [form,     setForm]     = useState({ employee: '', date: getTodayDate(), status: 'Present' });
  const [errors,   setErrors]   = useState({});
  const [loading,  setLoading]  = useState(false);
  const [apiError, setApiError] = useState('');

  // Every time the modal opens, reset the form with today's date
  useEffect(() => {
    if (open) {
      setForm({ employee: '', date: getTodayDate(), status: 'Present' });
      setErrors({});
      setApiError('');
    }
  }, [open]);

  // Update a single field and clear its error
  const handleChange = (field) => (e) => {
    setForm(prev => ({ ...prev, [field]: e.target.value }));
    setErrors(prev => ({ ...prev, [field]: '' }));
    setApiError('');
  };

  // Validate the form before sending to server
  const validate = () => {
    const errs = {};
    if (!form.employee) errs.employee = 'Please select an employee.';
    if (!form.date)     errs.date     = 'Date is required.';
    if (!form.status)   errs.status   = 'Status is required.';
    return errs;
  };

  const handleSubmit = async () => {
    const errs = validate();
    if (Object.keys(errs).length > 0) {
      setErrors(errs);
      return;
    }

    setLoading(true);
    setApiError('');
    try {
      // Send to backend — employee must be a number (the DB id)
      await onMark({
        employee: Number(form.employee),
        date:     form.date,
        status:   form.status,
      });
      onClose(); // close on success
    } catch (err) {
      // Show server error, e.g. "Attendance for this date already exists"
      setApiError(err.friendlyMessage || 'Failed to mark attendance.');
    } finally {
      setLoading(false);
    }
  };

  return (
    <Modal
      open={open}
      onClose={onClose}
      title="Mark Attendance"
      subtitle="Record attendance status for an employee."
      footer={
        <>
          <button className="btn btn-ghost" onClick={onClose} disabled={loading}>
            Cancel
          </button>
          <button className="btn btn-accent" onClick={handleSubmit} disabled={loading}>
            {loading && <span className="spinner" />}
            Mark Attendance
          </button>
        </>
      }
    >
      {apiError && <div className="alert alert-error">⚠ {apiError}</div>}

      <div className="form-grid">

        {/* Employee dropdown — lists all employees */}
        <div className="form-group">
          <label className="form-label">
            Employee <span style={{ color: 'var(--red)' }}>*</span>
          </label>
          <select
            className={`form-select ${errors.employee ? 'error' : ''}`}
            value={form.employee}
            onChange={handleChange('employee')}
          >
            <option value="">Select an employee</option>
            {employees.map(emp => (
              <option key={emp.id} value={emp.id}>
                {emp.full_name} ({emp.employee_id})
              </option>
            ))}
          </select>
          {errors.employee && <span className="form-error">⚠ {errors.employee}</span>}
        </div>

        {/* Date and Status side by side */}
        <div className="form-grid form-grid-2">

          <div className="form-group">
            <label className="form-label">
              Date <span style={{ color: 'var(--red)' }}>*</span>
            </label>
            {/* max={getTodayDate()} prevents selecting future dates */}
            <input
              type="date"
              className={`form-input ${errors.date ? 'error' : ''}`}
              value={form.date}
              onChange={handleChange('date')}
              max={getTodayDate()}
            />
            {errors.date && <span className="form-error">⚠ {errors.date}</span>}
          </div>

          <div className="form-group">
            <label className="form-label">
              Status <span style={{ color: 'var(--red)' }}>*</span>
            </label>
            <select className="form-select" value={form.status} onChange={handleChange('status')}>
              <option value="Present">✓ Present</option>
              <option value="Absent">✗ Absent</option>
            </select>
          </div>

        </div>
      </div>
    </Modal>
  );
}
