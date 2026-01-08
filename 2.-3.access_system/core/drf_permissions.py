from rest_framework.response import Response
from rest_framework import status

def check_permission(request, permission_code):
    if not request.user or not request.user.is_authenticated:
        return Response({"error": "Unauthorized"}, status=status.HTTP_401_UNAUTHORIZED)

    permissions = request.user.role.rolepermission_set.values_list(
        "permission__code", flat=True
    )

    if permission_code not in permissions:
        return Response({"error": "Forbidden"}, status=status.HTTP_403_FORBIDDEN)

    return None
