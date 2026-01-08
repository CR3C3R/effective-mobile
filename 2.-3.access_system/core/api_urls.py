from django.urls import path
from .api_views import documents_view, reports_view, employees_view

urlpatterns = [
    path('documents/', documents_view),
    path('reports/', reports_view),
    path('employees/', employees_view),
]
