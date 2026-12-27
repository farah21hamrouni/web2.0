from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'doctor',
        'patient',
        'appointment_date',
        'appointment_time',
        'status',
        'duration_minutes',
    )

    list_filter = (
        'status',
        'appointment_date',
        'doctor__specialty',
    )

    search_fields = (
        'doctor__user__first_name',
        'doctor__user__last_name',
        'patient__user__first_name',
        'patient__user__last_name',
        'reason',
    )

    ordering = ('appointment_date', 'appointment_time')

    readonly_fields = ('created_at',)