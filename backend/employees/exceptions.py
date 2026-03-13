# ============================================================
# exceptions.py — Makes all error responses look consistent
#
# By default, Django REST Framework returns errors in its own
# format. This custom handler makes ALL errors look the same:
# { success: false, message: "...", errors: {...} }
#
# So the frontend always knows what format to expect.
# ============================================================

from rest_framework.views import exception_handler
from rest_framework.response import Response
from rest_framework import status


def custom_exception_handler(exc, context):
    # First, let DRF handle it normally
    response = exception_handler(exc, context)

    if response is not None:
        errors = response.data

        # Try to pull out a simple human-readable message
        message = "An error occurred."

        if isinstance(errors, dict):
            # Take the first error message from the dict
            first_key = next(iter(errors))
            first_val = errors[first_key]
            if isinstance(first_val, list) and first_val:
                message = str(first_val[0])
            elif isinstance(first_val, str):
                message = first_val
        elif isinstance(errors, list) and errors:
            message = str(errors[0])

        # Return our consistent error format
        return Response({
            'success': False,
            'message': message,
            'errors':  errors,
        }, status=response.status_code)

    # If it's an unexpected server crash, return a generic message
    return Response({
        'success': False,
        'message': 'Something went wrong on the server. Please try again.',
    }, status=status.HTTP_500_INTERNAL_SERVER_ERROR)
