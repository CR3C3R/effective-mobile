from django.http import JsonResponse

def check_access(request, resource):
    if not request.user.is_authenticated:
        return JsonResponse({"error": "Unauthorized"}, status=401)

    perms = request.user.role.rolepermission_set.values_list(
        "permission__id", flat=True
    )

    if resource.required_permission.id not in perms:
        return JsonResponse({"error": "Forbidden"}, status=403)

    return None
