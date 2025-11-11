from drf_spectacular.utils import extend_schema, OpenApiParameter
from rest_framework import generics, status
from rest_framework.response import Response
from .models import Incident
from .serializers import IncidentSerializer


class IncidentCreateView(generics.CreateAPIView):
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer


@extend_schema(
    parameters=[
        OpenApiParameter(
            name='status',
            description='Фильтр по статусу инцидента',
            required=False,
            type=str,
            enum=['new', 'in_progress', 'resolved', 'closed']
        )
    ]
)
class IncidentListView(generics.ListAPIView):
    serializer_class = IncidentSerializer

    def get_queryset(self):
        status_param = self.request.query_params.get('status')
        if status_param:
            return Incident.objects.filter(status=status_param)
        return Incident.objects.all()


class IncidentUpdateStatusView(generics.UpdateAPIView):
    queryset = Incident.objects.all()
    serializer_class = IncidentSerializer
    lookup_field = 'id'

    def patch(self, request, *args, **kwargs):
        incident = self.get_object()
        new_status = request.data.get('status')
        if new_status not in dict(Incident.STATUS_CHOICES):
            return Response({"error": "Invalid status"}, status=status.HTTP_400_BAD_REQUEST)
        incident.status = new_status
        incident.save()
        return Response(IncidentSerializer(incident).data)
