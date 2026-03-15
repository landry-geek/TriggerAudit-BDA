from django.urls import path
from . import views

urlpatterns = [

    path('', views.audit_view, name="audit_view"),

]