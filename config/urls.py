from django.contrib import admin
from django.urls import path, include

urlpatterns = [

    path('admin/', admin.site.urls),

    path('versements/', include('versements.urls')),

    path('audit/', include('audit.urls')),
]