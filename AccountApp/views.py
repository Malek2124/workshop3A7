from AppointementApp.models import Appointement
from AppointementApp.forms import AppointementForm
from django.http import Http404, HttpResponse
from django.shortcuts import get_object_or_404, render
from django.urls import reverse, reverse_lazy
from django.views.generic import CreateView, ListView, UpdateView

from .forms import InscvriptionPatientForm
from .models import Doctor, Patient
from django.contrib.auth.mixins import LoginRequiredMixin
from django.contrib.auth.decorators import login_required

# Create your views here.
def home(req,name):
    return HttpResponse(f"Hello {name}")
'''
def listDoctor(request):
    liste=Doctor.objects.all()
    return render(request, 'accounts/liste.html', {
        'doctors': liste
    })'''
class ListDoctorView(LoginRequiredMixin, ListView):
    model=Doctor
    template_name='accounts/liste.html'
    context_object_name ='doctors'

class AddDoctorView(CreateView):
    model=Doctor
    template_name='accounts/form.html'
    fields= '__all__'
    success_url = reverse_lazy('listedoctors')
@login_required
def detailDoctor(req,id):
    try:
        doctor=Doctor.objects.get(pk=id)
        liste_app=doctor.appointements.all()
    except Doctor.DoesNotExist:
        raise Http404("le docteur n'existe pas")
    return render(req,'accounts/detail_doctor.html', {
        'doc':doctor , 'liste':liste_app
    })
class ListPatientView(ListView):
    model= Patient
    template_name='accounts/liste_patient.html'
    context_object_name ='patients'
class MesRdvs(ListView):
    #model=Appointement
    template_name = 'accounts/RendezVousByPatient.html'
    context_object_name = 'rendezvous'
    def get_queryset(self):
        self.patient= get_object_or_404(Patient,pk=self.kwargs['user_id'])
        return (Appointement.objects.filter(patient=self.patient)
                .select_related('doctor'))
    def get_context_data(self, **kwargs):
        context = super().get_context_data(**kwargs)
        context['patient']=self.patient
        return context


class UpdateRdvView(LoginRequiredMixin, UpdateView):
    model = Appointement
    #fields: ClassVar = ['appointment_date', 'status']
    form_class = AppointementForm
    template_name = 'accounts/rev_patient_form.html'
    def get_success_url(self):
        return reverse('ListeRendezvousByPatient', args=[self.object.patient_id])
    
class DeleteAppointmentView(LoginRequiredMixin, UpdateView):
    model = Appointement
    template_name = 'accounts/delete_appointment.html'
    def get_success_url(self):
        return reverse('ListeRendezvousByPatient', args=[self.object.patient_id])

class PatientCreateView(LoginRequiredMixin, CreateView):
    model = Patient
    template_name = 'accounts/forms_patient.html'
    form_class = InscvriptionPatientForm
    success_url = reverse_lazy('login')
        