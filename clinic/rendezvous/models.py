from django.db import models
from django.contrib.auth.models import User

# ---- TimeSlot ----
# This represents one available time and date for a meeting.
# Example: 2025-11-05 14:00 might be one slot that patients can book.
class TimeSlot(models.Model):
    date = models.DateTimeField(unique=True)  # unique = no duplicates for the same time
    is_available = models.BooleanField(default=True)  # true = can be booked, false = already taken

    def __str__(self):
        # this makes it look nice when shown in admin
        return self.date.strftime("%Y-%m-%d %H:%M")


# ---- RendezVous ----
# This model links a patient to a booked slot.
# It also stores the status (pending / confirmed / canceled).
class RendezVous(models.Model):
    STATUS_CHOICES = [
        ('pending', 'En attente'),   # waiting for confirmation
        ('confirmed', 'Confirmé'),   # confirmed by admin/doctor
        ('canceled', 'Annulé'),      # canceled by patient
    ]

    # the patient who booked the slot
    patient = models.ForeignKey(User, on_delete=models.CASCADE)

    # one slot can only belong to one appointment
    slot = models.OneToOneField(TimeSlot, on_delete=models.CASCADE)

    # the status of the booking
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='pending')

    # optional reason or note
    motif = models.CharField(max_length=255, blank=True, null=True)

    # when it was created
    booked_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        return f"{self.patient.username} - {self.slot.date.strftime('%Y-%m-%d %H:%M')} ({self.status})"
