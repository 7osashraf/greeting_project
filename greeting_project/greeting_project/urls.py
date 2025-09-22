from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),    # صفحة الإدارة
    path('', include('greetings.urls')), # ربط تطبيق greetings
]