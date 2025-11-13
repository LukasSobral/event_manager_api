import csv
from django.http import HttpResponse
from rest_framework.decorators import api_view, permission_classes
from rest_framework.response import Response
from rest_framework import status, permissions
from django.db.models import Count
from .models import Event, Participant, EventParticipant


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def export_events_csv(request):
    """📄 Exporta todos os eventos em formato CSV"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="events_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['ID', 'Nome', 'Tema', 'Data'])

    for event in Event.objects.all().order_by('date'):
        writer.writerow([event.id, event.name, event.theme, event.date])

    return response


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def export_participants_csv(request):
    """📄 Exporta todos os participantes em formato CSV"""
    response = HttpResponse(content_type='text/csv')
    response['Content-Disposition'] = 'attachment; filename="participants_report.csv"'

    writer = csv.writer(response)
    writer.writerow(['ID', 'Nome', 'Email', 'Preferências'])

    for p in Participant.objects.all().order_by('full_name'):
        writer.writerow([p.id, p.full_name, p.email, p.preferences])

    return response


@api_view(['GET'])
@permission_classes([permissions.IsAuthenticated])
def summary_report(request):
    """📈 Estatísticas gerais do sistema"""
    total_events = Event.objects.count()
    total_participants = Participant.objects.count()

    events_by_theme = (
        Event.objects.values('theme')
        .annotate(total=Count('id'))
        .order_by('-total')
    )

    participants_by_event = (
        EventParticipant.objects.values('event__name')
        .annotate(total=Count('participant'))
        .order_by('-total')
    )

    data = {
        "total_events": total_events,
        "total_participants": total_participants,
        "events_by_theme": list(events_by_theme),
        "participants_by_event": list(participants_by_event),
    }

    return Response(data, status=status.HTTP_200_OK)
