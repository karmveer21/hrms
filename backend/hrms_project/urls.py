# ============================================================
# urls.py — The "traffic director" of our backend
# Every URL request comes here first, then gets sent
# to the right app to handle it
# ============================================================

from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django's built-in admin panel — visit /admin/ in browser
    path('admin/', admin.site.urls),

    # All our API routes start with /api/
    # Django passes them to employees/urls.py to handle
    path('api/', include('employees.urls')),
]
