import django_filters
from .models import Event, Participant


class EventFilter(django_filters.FilterSet):
    name = django_filters.CharFilter(lookup_expr='icontains')
    theme = django_filters.CharFilter(lookup_expr='icontains')
    date__gte = django_filters.DateFilter(field_name='date', lookup_expr='gte')
    date__lte = django_filters.DateFilter(field_name='date', lookup_expr='lte')

    class Meta:
        model = Event
        fields = ['name', 'theme', 'date__gte', 'date__lte']


class ParticipantFilter(django_filters.FilterSet):
    full_name = django_filters.CharFilter(lookup_expr='icontains')
    email = django_filters.CharFilter(lookup_expr='icontains')
    preferences = django_filters.CharFilter(lookup_expr='icontains')

    class Meta:
        model = Participant
        fields = ['full_name', 'email', 'preferences']
