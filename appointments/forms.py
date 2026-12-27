
from django import forms
from django.utils import timezone

from .models import Appointment
from accounts.models import Doctor


class AppointmentForm(forms.ModelForm):

    class Meta:
        model = Appointment

        fields = [
            'doctor',
            'appointment_date',
            'appointment_time',
            'duration_minutes',
            'reason',
        ]

        widgets = {
            'appointment_date': forms.DateInput(
                attrs={'type': 'date'}
            ),

            'appointment_time': forms.TimeInput(
                attrs={'type': 'time'}
            ),

            'reason': forms.Textarea(
                attrs={'rows': 4}
            ),
        }

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

        self.fields['doctor'].queryset = (
            Doctor.objects.select_related(
                'user', 'specialty'
            )
        )

    def clean(self):

        cleaned_data = super().clean()

        doctor = cleaned_data.get('doctor')
        appointment_date = cleaned_data.get('appointment_date')
        appointment_time = cleaned_data.get('appointment_time')
        duration = cleaned_data.get('duration_minutes')

        if not all([
            doctor,
            appointment_date,
            appointment_time,
            duration
        ]):
            return cleaned_data

        if appointment_date < timezone.localdate():
            self.add_error(
                'appointment_date',
                'You cannot book an appointment in the past.'
            )
            return cleaned_data

        if duration <= 0:
            self.add_error(
                'duration_minutes',
                'Duration must be greater than zero.'
            )
            return cleaned_data

        from datetime import datetime, timedelta

        start = datetime.combine(
            appointment_date,
            appointment_time
        )

        end = start + timedelta(minutes=duration)

        conflicting = Appointment.objects.filter(
            doctor=doctor,
            appointment_date=appointment_date
        ).exclude(
            status='CANCELLED'
        )

        if self.instance.pk:
            conflicting = conflicting.exclude(
                pk=self.instance.pk
            )

        for appointment in conflicting:
            existing_start = datetime.combine(
                appointment.appointment_date,
                appointment.appointment_time
            )

            existing_end = existing_start + timedelta(
                minutes=appointment.duration_minutes
            )

            if start < existing_end and end > existing_start:
                self.add_error(
                    'appointment_time',
                    'The doctor already has an appointment during this time.'
                )
                break

        return cleaned_data
