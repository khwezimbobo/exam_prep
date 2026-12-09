from django.urls import path
from rest_framework.routers import DefaultRouter
from .views import ForecastReportView, berthViewSet

router = DefaultRouter()

router.register(r'berth-allocations', berthViewSet)

urlpatterns = [
    path('report/', ForecastReportView.as_view())
]

urlpatterns += router.urls
