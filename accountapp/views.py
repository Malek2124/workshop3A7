from django.http import Http404, HttpResponse
from django.shortcuts import render
from django.urls import reverse_lazy
from django.views.generic import CreateView, ListView

from accountapp.models import Doctor


# Create your views here.
def home(request, name):
    return HttpResponse(f"Welcome {name}")
'''def listDoctors(request):
    liste=Doctor.objects.all()
    return render(request, 'account/liste.html', {'doctors': liste})'''
class ListDoctorsView(ListView):
    model=Doctor
    template_name='account/liste.html'
    context_object_name='doctors'
class AddDoctorView(CreateView):
    model = Doctor
    template_name = 'account/form.html'
    fields = '__all__'  # Specify the fields you want to include in the form
    success_url = reverse_lazy('listDoctors')  # Redirect to the list of doctors after successful creation
def detailDoctor(request, id):
    try:
        doctor = Doctor.objects.get(pk=id) 
        liste_app=doctor.appointments.all()
    except Doctor.DoesNotExist:
        raise Http404("Doctor not found")
    return render(request, 'account/detail_doctor.html', {'doctor': doctor, 'liste': liste_app})

  