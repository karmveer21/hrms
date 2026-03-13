// ============================================================
// AddEmployeeModal.jsx — Form to add a new employee
//
// This component:
// 1. Shows a modal with a form (ID, name, email, department)
// 2. Validates the form on the frontend before sending
// 3. Calls the backend API to create the employee
// 4. Shows any errors from the server (e.g. duplicate email)
//
// Props:
//   open     — show/hide the modal
//   onClose  — close the modal
//   onCreate — function to call with form data to create employee
// ============================================================

import { useState } from 'react';
import Modal from './Modal';

// All available department options
const DEPARTMENTS = [
  'Engineering', 'Marketing', 'Sales', 'HR',
  'Finance', 'Operations', 'Design', 'Legal', 'Other'
];

// Empty form state — used when modal opens or resets
const emptyForm = { employee_id: '', full_name: '', email: '', department: '' };

export default function AddEmployeeModal({ open, onClose, onCreate }) {
  const [form,     setForm]     = useState(emptyForm); // current form values
  const [errors,   setErrors]   = useState({});        // field-level error messages
  const [loading,  setLoading]  = useState(false);     // is API call in progress?
  const [apiError, setApiError] = useState('');        // error from the server

  // Update a single form field and clear its error
  const handleChange = (field) => (e) => {
    setForm(prev => ({ ...prev, [field]: e.target.value }));
    setErrors(prev => ({ ...prev, [field]: '' }));  // clear that field's error
    setApiError('');  // clear any server error
  };

  // Frontend validation — runs before sending to the server
  const validate = () => {
    const errs = {};
    if (!form.employee_id.trim()) errs.employee_id = 'Employee ID is required.';
    if (!form.full_name.trim())   errs.full_name   = 'Full name is required.';
    if (!form.email.trim()) {
      errs.email = 'Email is required.';
    } else if (!/^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(form.email)) {
      errs.email = 'Enter a valid email address.';
    }
    if (!form.department) errs.department = 'Please select a department.';
    return errs;
  };

  // Called when user clicks "Add Employee"
  const handleSubmit = async () => {
    // 1. Validate the form first
    const errs = validate();
    if (Object.keys(errs).length > 0) {
      setErrors(errs);
      return; // stop here — don't call the API
    }

    // 2. Call the API
    setLoading(true);
    setApiError('');
    try {
      await onCreate(form);     // this calls createEmployee in the parent
      setForm(emptyForm);       // reset the form
      setErrors({});
      onClose();                // close the modal on success
    } catch (err) {
      // Show the error from the server (e.g. "Email already exists")
      setApiError(err.friendlyMessage || 'Failed to create employee.');
    } finally {
      setLoading(false);
    }
  };

  // Reset everything when modal is closed
  const handleClose = () => {
    setForm(emptyForm);
    setErrors({});
    setApiError('');
    onClose();
  };

  return (
    <Modal
      open={open}
      onClose={handleClose}
      title="Add New Employee"
      subtitle="Fill in the details to register a new employee."
      footer={
        <>
          <button className="btn btn-ghost" onClick={handleClose} disabled={loading}>
            Cancel
          </button>
          <button className="btn btn-primary" onClick={handleSubmit} disabled={loading}>
            {loading && <span className="spinner" />}
            Add Employee
          </button>
        </>
      }
    >
      {/* Show server-side error at the top if any */}
      {apiError && (
        <div className="alert alert-error" style={{ marginBottom: 16 }}>
          ⚠ {apiError}
        </div>
      )}

      <div className="form-grid">

        {/* Employee ID and Full Name side by side */}
        <div className="form-grid form-grid-2">
          <div className="form-group">
            <label className="form-label">Employee ID <span>*</span></label>
            <input
              className={`form-input ${errors.employee_id ? 'error' : ''}`}
              placeholder="e.g. EMP001"
              value={form.employee_id}
              onChange={handleChange('employee_id')}
            />
            {errors.employee_id && <span className="form-error">⚠ {errors.employee_id}</span>}
          </div>

          <div className="form-group">
            <label className="form-label">Full Name <span>*</span></label>
            <input
              className={`form-input ${errors.full_name ? 'error' : ''}`}
              placeholder="Jane Doe"
              value={form.full_name}
              onChange={handleChange('full_name')}
            />
            {errors.full_name && <span className="form-error">⚠ {errors.full_name}</span>}
          </div>
        </div>

        {/* Email — full width */}
        <div className="form-group">
          <label className="form-label">Email Address <span>*</span></label>
          <input
            type="email"
            className={`form-input ${errors.email ? 'error' : ''}`}
            placeholder="jane@company.com"
            value={form.email}
            onChange={handleChange('email')}
          />
          {errors.email && <span className="form-error">⚠ {errors.email}</span>}
        </div>

        {/* Department dropdown */}
        <div className="form-group">
          <label className="form-label">Department <span>*</span></label>
          <select
            className={`form-select ${errors.department ? 'error' : ''}`}
            value={form.department}
            onChange={handleChange('department')}
          >
            <option value="">Select a department</option>
            {DEPARTMENTS.map(dept => (
              <option key={dept} value={dept}>{dept}</option>
            ))}
          </select>
          {errors.department && <span className="form-error">⚠ {errors.department}</span>}
        </div>

      </div>
    </Modal>
  );
}
