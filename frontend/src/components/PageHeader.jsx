// ============================================================
// PageHeader.jsx — The top bar on every page
//
// Shows the page title, a subtitle, and optional action buttons
// (like "Add Employee" or "Mark Attendance").
//
// Props:
//   title    — page name, e.g. "Employees"
//   subtitle — small text below title, e.g. "12 total employees"
//   actions  — buttons to show on the right side
// ============================================================

export default function PageHeader({ title, subtitle, actions }) {
  return (
    <div className="page-header">

      {/* Left side: title and subtitle */}
      <div className="page-header-left">
        <h2>{title}</h2>
        {subtitle && <p>{subtitle}</p>}
      </div>

      {/* Right side: action buttons (if any) */}
      {actions && (
        <div style={{ display: 'flex', gap: 10 }}>
          {actions}
        </div>
      )}

    </div>
  );
}
