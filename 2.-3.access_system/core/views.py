from django.shortcuts import render
from .models import Resource
from .permissions import check_access

def dashboard(request):
    resource = Resource.objects.get(name="Dashboard")
    error = check_access(request, resource)
    if error:
        return error
    return render(request, "dashboard.html")
