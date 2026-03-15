from django.urls import path
from . import views

urlpatterns = [

    path('', views.liste_versements, name="liste_versements"),

    path('add/', views.add_versement, name="add_versement"),

    path('delete/<int:id>/', views.delete_versement, name="delete_versement"),

    path(    'update/<int:id>/', views.update_versement, name="update_versement")
]