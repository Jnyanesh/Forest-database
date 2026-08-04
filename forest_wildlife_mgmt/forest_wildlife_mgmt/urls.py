# forest_wildlife_mgmt/urls.py
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('forest_app.urls')),
    path('accounts/', include('django.contrib.auth.urls')),  # Make sure this line includes your app urls
]
