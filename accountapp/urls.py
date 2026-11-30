from django.urls import path

from .views import *

urlpatterns = [
    path('home/<str:name>/', home, name='homePage'),
    path('doctors/create/', ListDoctorsView.as_view(), name='listDoctors'),
    path('doctors/add/', AddDoctorView.as_view(), name='createDoctor'),
    path('doctors/<int:id>/', detailDoctor, name='detailDoctor'),
]
