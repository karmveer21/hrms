// ============================================================
// useEmployees.js — Custom React hook for employee data
//
// A "hook" is a reusable piece of logic that components share.
// Instead of writing the same fetch/create/delete code in
// every component, we write it once here.
//
// Components use it like:
//   const { employees, loading, fetchEmployees } = useEmployees();
// ============================================================

import { useState, useCallback } from 'react';
import { employeeApi } from '../api';

export function useEmployees() {
  // employees = the array of employee objects from the server
  const [employees, setEmployees] = useState([]);

  // loading = true while we're waiting for the server to respond
  const [loading, setLoading] = useState(false);

  // error = error message string if something went wrong
  const [error, setError] = useState(null);

  // fetchEmployees — loads all employees from the backend
  // useCallback prevents this function from being recreated
  // on every render (performance optimization)
  const fetchEmployees = useCallback(async () => {
    setLoading(true);
    setError(null);
    try {
      const response = await employeeApi.getAll();
      setEmployees(response.data.data || []);
    } catch (err) {
      setError(err.friendlyMessage || 'Failed to load employees.');
    } finally {
      setLoading(false);  // always stop the spinner, success or fail
    }
  }, []);

  // createEmployee — sends new employee data to the backend
  const createEmployee = async (formData) => {
    const response = await employeeApi.create(formData);
    const newEmployee = response.data.data;

    // Add the new employee to the top of our local list
    // so it appears immediately without re-fetching
    setEmployees((currentList) => [newEmployee, ...currentList]);
    return newEmployee;
  };

  // deleteEmployee — removes an employee from the backend
  const deleteEmployee = async (id) => {
    await employeeApi.delete(id);

    // Remove the deleted employee from our local list immediately
    setEmployees((currentList) => currentList.filter((emp) => emp.id !== id));
  };

  // Return everything a component needs
  return { employees, loading, error, fetchEmployees, createEmployee, deleteEmployee };
}
