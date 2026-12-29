from django.urls import path

from .views import (
    AddDoctorView,
    ListDoctorView,
    MesRdvs,
    PatientCreateView,
    UpdateRdvView,
    detailDoctor,
    home,
    ListPatientView,
)

urlpatterns = [
    path('home/<str:name>/',home,name='homePage'),
    path('doctors/',ListDoctorView.as_view(),name='listedoctors'),
    path('doctors/<int:id>',detailDoctor,
         name='detaildoctor'),
    path('doctors/create/',AddDoctorView.as_view(),
                  name='createdoctor'),
    path('patients/list/', ListPatientView.as_view(), name='listpatientsView'),
    path('mes_rdv/<int:user_id>/', MesRdvs.as_view(), name='ListeRendezvousByPatient'),
    path('patient/<int:pk>/rendezvous/update/', UpdateRdvView.as_view(), name='updateRDVByPatient'),
    path('patient/register/', PatientCreateView.as_view(), name='patient_register'),
]