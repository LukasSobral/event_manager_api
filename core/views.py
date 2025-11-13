from rest_framework import viewsets, filters
from rest_framework.decorators import action
from .models import Event, Participant, EventParticipant
from django_filters.rest_framework import DjangoFilterBackend
from .serializers import EventSerializer, ParticipantSerializer, EventParticipantSerializer
from .permissions import IsAdminOrReadOnly
from .filters import EventFilter, ParticipantFilter


class EventViewSet(viewsets.ModelViewSet):
    queryset = Event.objects.all().order_by('-date')
    serializer_class = EventSerializer
    permission_classes = [IsAdminOrReadOnly]

    # 🔍 Habilitando filtros e busca
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = EventFilter
    search_fields = ['name', 'theme']
    ordering_fields = ['date', 'name']
    ordering = ['-date']


    @action(detail=True, methods=['get'], url_path='participants')
    def participants(self, request, pk=None):
        event = self.get_object()
        participants = Participant.objects.filter(
            events__event=event
        ).order_by('full_name')

        serializer = ParticipantSerializer(participants, many=True)
        return Response(serializer.data)

class ParticipantViewSet(viewsets.ModelViewSet):
    queryset = Participant.objects.all().order_by('full_name')
    serializer_class = ParticipantSerializer
    permission_classes = [IsAdminOrReadOnly]

    # 🔍 Filtros e busca
    filter_backends = [DjangoFilterBackend, filters.SearchFilter, filters.OrderingFilter]
    filterset_class = ParticipantFilter
    search_fields = ['full_name', 'email', 'preferences']
    ordering_fields = ['full_name']
    ordering = ['full_name']



class EventParticipantViewSet(viewsets.ModelViewSet):
    queryset = EventParticipant.objects.all()
    serializer_class = EventParticipantSerializer
    permission_classes = [IsAdminOrReadOnly]
