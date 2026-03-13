// ============================================================
// Modal.jsx — A reusable popup dialog component
//
// Props:
//   open     — true/false, controls whether modal shows
//   onClose  — function to call when user closes the modal
//   title    — heading text
//   subtitle — smaller text below heading
//   children — the form or content inside the modal
//   footer   — buttons at the bottom (Cancel / Submit etc.)
// ============================================================

import { useEffect } from 'react';

export default function Modal({ open, onClose, title, subtitle, children, footer }) {

  // When modal is open, prevent the page behind it from scrolling
  useEffect(() => {
    if (open) {
      document.body.style.overflow = 'hidden';
    } else {
      document.body.style.overflow = '';
    }
    // Cleanup: restore scroll when component unmounts
    return () => { document.body.style.overflow = ''; };
  }, [open]);

  // If open=false, render nothing at all
  if (!open) return null;

  return (
    // The dark overlay behind the modal
    // Clicking the overlay (not the modal itself) closes it
    <div
      className="modal-overlay"
      onClick={(e) => {
        // Only close if the click was directly on the overlay,
        // not on the modal box inside it
        if (e.target === e.currentTarget) onClose();
      }}
    >
      {/* The white modal box */}
      <div className="modal">

        {/* Header: title + close button */}
        <div className="modal-header">
          <div>
            <h3>{title}</h3>
            {subtitle && <p>{subtitle}</p>}
          </div>
          <button className="btn btn-ghost btn-icon btn-sm" onClick={onClose} aria-label="Close">
            {/* X icon */}
            <svg width="16" height="16" fill="none" stroke="currentColor" strokeWidth="2" viewBox="0 0 24 24">
              <line x1="18" y1="6" x2="6" y2="18"/>
              <line x1="6" y1="6" x2="18" y2="18"/>
            </svg>
          </button>
        </div>

        {/* Body: whatever content is passed as children */}
        <div className="modal-body">{children}</div>

        {/* Footer: action buttons like Cancel / Save */}
        {footer && <div className="modal-footer">{footer}</div>}

      </div>
    </div>
  );
}
