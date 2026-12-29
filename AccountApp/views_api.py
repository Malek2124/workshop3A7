from rest_framework import viewsets
from .models import Speciality
from .serializers import SpecialitySerializer
from .models import Doctor
from .serializers import DoctorSerializer


class SpecialityViewSet(viewsets.ModelViewSet):
    queryset=Speciality.objects.all()
    serializer_class= SpecialitySerializer
class DoctorViewSet(viewsets.ModelViewSet):
    queryset=Doctor.objects.all()
    serializer_class= DoctorSerializer