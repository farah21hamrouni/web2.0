
from django.db import models
from django.db.models import Q
from accounts.models import Doctor, Patient


class Appointment(models.Model):

    STATUS_CHOICES = [
        ('PENDING', 'Pending'),
        ('CONFIRMED', 'Confirmed'),
        ('CANCELLED', 'Cancelled'),
    ]

    doctor = models.ForeignKey(
        Doctor,
        on_delete=models.PROTECT,
        related_name='appointments'
    )

    patient = models.ForeignKey(
        Patient,
        on_delete=models.PROTECT,
        related_name='appointments'
    )

    appointment_date = models.DateField()

    appointment_time = models.TimeField()

    duration_minutes = models.PositiveIntegerField(
        default=30
    )

    reason = models.TextField()

    status = models.CharField(
        max_length=10,
        choices=STATUS_CHOICES,
        default='PENDING'
    )

    prescription = models.FileField(
        upload_to='prescriptions/',
        blank=True,
        null=True
    )

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        ordering = ['appointment_date', 'appointment_time']

        constraints = [
            models.UniqueConstraint(
                fields=[
                    'doctor',
                    'appointment_date',
                    'appointment_time'
                ],
                name='unique_doctor_appointment_time'
            ),
            models.CheckConstraint(
                condition=Q(duration_minutes__gt=0),
                name='appointment_duration_positive'
            ),
        ]

    def __str__(self):
        return (
            f"{self.doctor} - {self.patient} - "
            f"{self.appointment_date}"
        )
