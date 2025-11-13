from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import EventViewSet, ParticipantViewSet, EventParticipantViewSet
from . import reports_views


router = DefaultRouter()
router.register(r'events', EventViewSet)
router.register(r'participants', ParticipantViewSet)
router.register(r'registrations', EventParticipantViewSet)

urlpatterns = router.urls


urlpatterns += [
    path('reports/events/', reports_views.export_events_csv, name='export-events'),
    path('reports/participants/', reports_views.export_participants_csv, name='export-participants'),
    path('reports/summary/', reports_views.summary_report, name='summary-report'),
]