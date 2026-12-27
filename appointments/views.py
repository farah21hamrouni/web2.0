
from django.shortcuts import (
    render,
    redirect,
    get_object_or_404
)

from django.contrib.auth.decorators import login_required
from django.core.exceptions import PermissionDenied

from accounts.models import Patient
from .models import Appointment
from .forms import AppointmentForm


# 1. Display appointments
@login_required
def appointment_list(request):

    if request.user.is_superuser:
        appointments = Appointment.objects.all()

    elif request.user.role == 'PATIENT':
        appointments = Appointment.objects.filter(
            patient__user=request.user
        )

    elif request.user.role == 'DOCTOR':
        appointments = Appointment.objects.filter(
            doctor__user=request.user
        )

    else:
        raise PermissionDenied

    return render(
        request,
        'appointments/appointment_list.html',
        {'appointments': appointments}
    )


# 2. Display appointment details
@login_required
def appointment_detail(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk
    )

    if request.user.is_superuser:
        pass

    elif request.user.role == 'PATIENT':
        if appointment.patient.user_id != request.user.id:
            raise PermissionDenied

    elif request.user.role == 'DOCTOR':
        if appointment.doctor.user_id != request.user.id:
            raise PermissionDenied

    else:
        raise PermissionDenied

    return render(
        request,
        'appointments/appointment_detail.html',
        {'appointment': appointment}
    )


# 3. Create appointment
@login_required
def appointment_create(request):

    if request.user.role != 'PATIENT':
        raise PermissionDenied

    patient = get_object_or_404(
        Patient,
        user=request.user
    )

    if request.method == 'POST':

        form = AppointmentForm(request.POST)

        if form.is_valid():

            appointment = form.save(commit=False)
            appointment.patient = patient
            appointment.save()

            return redirect('appointment_list')

    else:
        form = AppointmentForm()

    return render(
        request,
        'appointments/appointment_form.html',
        {
            'form': form,
            'title': 'Book an Appointment'
        }
    )


# 4. Update appointment
@login_required
def appointment_update(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk
    )

    if (
        request.user.role != 'PATIENT'
        or appointment.patient.user_id != request.user.id
        or appointment.status != 'PENDING'
    ):
        raise PermissionDenied

    if request.method == 'POST':

        form = AppointmentForm(
            request.POST,
            instance=appointment
        )

        if form.is_valid():

            form.save()

            return redirect('appointment_list')

    else:

        form = AppointmentForm(
            instance=appointment
        )

    return render(
        request,
        'appointments/appointment_form.html',
        {
            'form': form,
            'title': 'Update Appointment'
        }
    )


# 5. Cancel appointment
@login_required
def appointment_delete(request, pk):

    appointment = get_object_or_404(
        Appointment,
        pk=pk
    )

    if (
        request.user.role != 'PATIENT'
        or appointment.patient.user_id != request.user.id
        or appointment.status != 'PENDING'
    ):
        raise PermissionDenied

    if request.method == 'POST':

        appointment.status = 'CANCELLED'

        appointment.save(
            update_fields=['status']
        )

        return redirect('appointment_list')

    return render(
        request,
        'appointments/appointment_confirm_delete.html',
        {'appointment': appointment}
    )
