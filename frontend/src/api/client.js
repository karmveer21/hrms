// ============================================================
// client.js — Sets up Axios (our HTTP request library)
//
// Instead of writing fetch() everywhere, we configure Axios
// once here with our base URL and error handling.
// Every other file imports this to make API calls.
// ============================================================

import axios from 'axios';

// The backend URL — reads from .env file
// In development: http://localhost:8000/api
// In production: your deployed backend URL
const BASE_URL = process.env.REACT_APP_API_URL || 'http://localhost:8000/api';

// Create an Axios instance with shared settings
const api = axios.create({
  baseURL: BASE_URL,
  headers: { 'Content-Type': 'application/json' },
});

// Interceptor = code that runs on every response automatically
// Here we catch errors and pull out a human-readable message
api.interceptors.response.use(
  (response) => response,   // if successful, just return the response as-is

  (error) => {
    // Pull out the error message from the server response
    // or fall back to a generic network error message
    const friendlyMessage =
      error.response?.data?.message ||
      error.response?.data?.detail ||
      'Network error. Please check your connection.';

    // Attach the friendly message so components can easily show it
    return Promise.reject({ ...error, friendlyMessage });
  }
);

export default api;
