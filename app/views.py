from rest_framework import viewsets, status
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import IsAuthenticated
from rest_framework.filters import SearchFilter, OrderingFilter
from django_filters.rest_framework import DjangoFilterBackend
from .serializers import BerthSerializers
from .models import berth
from .tasks import generate_forecast_report
# Create your views here.
class berthViewSet(viewsets.ModelViewSet):
    queryset = berth.objects.all()
    filter_backends = [DjangoFilterBackend, SearchFilter, OrderingFilter]
    permission_classes = [IsAuthenticated]
    serializer_class = BerthSerializers
    search_fields = ['manifest_ref', 'vessel_name']
    filterset_fields = ['terminal_berth', 'booking_status']
    ordering_fields = ['berth_utilzation_pct', 'created_at']

    def get_queryset(self):
        return berth.objects.filter(organization=self.request.user.organizaton)

    def perform_create(self, serializer):
        return serializer.save(organization=self.request.user.organizaton)

    def perform_destroy(self, instance):
        return instance.organization != self.request.user.organizaton

    def perform_update(self, serializer):
        return serializer.save(organization=self.request.user.organizaton)

class ForecastReportView(APIView):
    permission_classes = [IsAuthenticated]

    def post(self, request):
        task = generate_forecast_report.delay()
        return Response(
            {
                "message": "forecast report queued successfully",
                "task_id": task.id
            },
            status=status.HTTP_202_ACCEPTED
        )
