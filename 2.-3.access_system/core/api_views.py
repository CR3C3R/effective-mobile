from rest_framework.decorators import api_view
from rest_framework.response import Response

from .mock_data import DOCUMENTS, REPORTS, EMPLOYEES
from .drf_permissions import check_permission

@api_view(['GET'])
def documents_view(request):
    error = check_permission(request, 'view_documents')
    if error:
        return error
    return Response(DOCUMENTS)

@api_view(['GET'])
def reports_view(request):
    error = check_permission(request, 'view_reports')
    if error:
        return error
    return Response(REPORTS)

@api_view(['GET'])
def employees_view(request):
    error = check_permission(request, 'view_employees')
    if error:
        return error
    return Response(EMPLOYEES)
