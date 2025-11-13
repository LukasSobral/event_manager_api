from django.db import models


class Event(models.Model):
    name = models.CharField(max_length=100)
    date = models.DateField()
    theme = models.CharField(max_length=100)

    def __str__(self):
        return f"{self.name} ({self.theme})"

class Participant(models.Model):
    full_name = models.CharField(max_length=120)
    email = models.EmailField(unique=True)
    preferences = models.CharField(max_length=200, blank=True)

    def __str__(self):
        return self.full_name


class EventParticipant(models.Model):
    event = models.ForeignKey(Event, on_delete=models.CASCADE, related_name='registrations')
    participant = models.ForeignKey(Participant, on_delete=models.CASCADE, related_name='events')

    class Meta:
        unique_together = ('event', 'participant')

    def __str__(self):
        return f"{self.participant.full_name} em {self.event.name}"