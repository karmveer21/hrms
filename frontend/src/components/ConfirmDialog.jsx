// ============================================================
// ConfirmDialog.jsx — A simple "Are you sure?" popup
//
// Used before any destructive action (like deleting an employee).
// Reuses the Modal component.
//
// Props:
//   open      — show/hide
//   onClose   — called when user clicks Cancel
//   onConfirm — called when user clicks Delete
//   title     — dialog heading
//   message   — description of what will be deleted
//   loading   — true while delete is in progress (disables buttons)
// ============================================================

import Modal from './Modal';

export default function ConfirmDialog({ open, onClose, onConfirm, title, message, loading }) {
  return (
    <Modal
      open={open}
      onClose={onClose}
      title={title || 'Confirm Action'}
      footer={
        <>
          {/* Cancel — closes the dialog without doing anything */}
          <button className="btn btn-ghost" onClick={onClose} disabled={loading}>
            Cancel
          </button>

          {/* Delete — calls the onConfirm function passed by parent */}
          <button className="btn btn-danger" onClick={onConfirm} disabled={loading}>
            {/* Show a spinner while the delete request is running */}
            {loading && <span className="spinner" />}
            Delete
          </button>
        </>
      }
    >
      {/* The warning message */}
      <p style={{ fontSize: '.9rem', color: 'var(--ink-soft)', lineHeight: 1.6 }}>
        {message}
      </p>
    </Modal>
  );
}
