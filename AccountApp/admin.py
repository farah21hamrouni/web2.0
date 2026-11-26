
from django.contrib import admin
from django.contrib.auth.admin import UserAdmin

from .models import User, Doctor, Patient, Specialty


@admin.register(User)
class CustomUserAdmin(UserAdmin):
    list_display = (
        'username',
        'first_name',
        'last_name',
        'email',
        'is_staff',
        'is_active',
    )

    search_fields = (
        'username',
        'first_name',
        'last_name',
        'email',
    )


@admin.register(Doctor)
class DoctorAdmin(admin.ModelAdmin):
    list_display = (
        'username',
        'first_name',
        'last_name',
        'license_number',
        'phone',
    )

    search_fields = (
        'first_name',
        'last_name',
        'license_number',
    )

    list_filter = ('specialties',)


@admin.register(Patient)
class PatientAdmin(admin.ModelAdmin):
    list_display = (
        'username',
        'first_name',
        'last_name',
        'national_id',
        'phone',
        'birth_date',
    )

    search_fields = (
        'first_name',
        'last_name',
        'national_id',
    )

    list_filter = ('birth_date',)


@admin.register(Specialty)
class SpecialtyAdmin(admin.ModelAdmin):
    list_display = ('id', 'name')
    search_fields = ('name',)
    ordering = ('name',)
