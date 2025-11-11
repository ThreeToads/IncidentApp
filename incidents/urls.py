from django.urls import path
from .views import IncidentCreateView, IncidentListView, IncidentUpdateStatusView

urlpatterns = [
    path('incidents/', IncidentListView.as_view(), name='incident-list'),
    path('incidents/create/', IncidentCreateView.as_view(), name='incident-create'),
    path('incidents/<int:id>/update-status/', IncidentUpdateStatusView.as_view(), name='incident-update-status'),
]
