
from django.contrib import admin
from .models import Appointment


@admin.register(Appointment)
class AppointmentAdmin(admin.ModelAdmin):

    list_display = (
        'id',
        'doctor',
        'patient',
        'appointment_date',
        'duration_minutes',
        'status',
        'created_at',
    )

    list_filter = (
        'status',
        'appointment_date',
        'created_at',
    )

    search_fields = (
        'doctor__first_name',
        'doctor__last_name',
        'patient__first_name',
        'patient__last_name',
        'reason',
    )

    ordering = ('-appointment_date',)

    readonly_fields = (
        'created_at',
        'updated_at',
    )

    fieldsets = (
        ('Informations du rendez-vous', {
            'fields': (
                'doctor',
                'patient',
                'appointment_date',
                'duration_minutes',
                'status',
            )
        }),

        ('Détails', {
            'fields': (
                'reason',
                'prescription',
            )
        }),

        ('Informations système', {
            'fields': (
                'created_at',
                'updated_at',
            )
        }),
    )
