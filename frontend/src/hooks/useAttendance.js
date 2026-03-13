// ============================================================
// useAttendance.js — Custom React hook for attendance data
//
// Same idea as useEmployees.js — keeps all attendance
// logic in one place so pages stay clean and simple.
// ============================================================

import { useState, useCallback } from 'react';
import { attendanceApi } from '../api';

export function useAttendance() {
  const [records, setRecords]   = useState([]);   // attendance records array
  const [loading, setLoading]   = useState(false); // are we fetching?
  const [error,   setError]     = useState(null);  // any error message

  // fetchAttendance — loads attendance records from backend
  // optional params: { employee_id: 1, date: '2024-03-15' }
  const fetchAttendance = useCallback(async (params = {}) => {
    setLoading(true);
    setError(null);
    try {
      const response = await attendanceApi.getAll(params);
      setRecords(response.data.data || []);
    } catch (err) {
      setError(err.friendlyMessage || 'Failed to load attendance records.');
    } finally {
      setLoading(false);
    }
  }, []);

  // markAttendance — saves a new attendance record to the backend
  const markAttendance = async (formData) => {
    const response  = await attendanceApi.create(formData);
    const newRecord = response.data.data;

    // Add new record to the top of the list immediately
    setRecords((currentList) => [newRecord, ...currentList]);
    return newRecord;
  };

  // removeRecord — deletes one attendance record
  const removeRecord = async (id) => {
    await attendanceApi.delete(id);

    // Remove it from local list immediately
    setRecords((currentList) => currentList.filter((r) => r.id !== id));
  };

  return { records, loading, error, fetchAttendance, markAttendance, removeRecord };
}
