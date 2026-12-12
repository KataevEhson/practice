from .views import *
from rest_framework.response import Response





def custom_staff_required(func):
    def wrapper(request, *args, **kwargs):
        if not request.user.is_staff:
            return Response({"message": "У вас нету статуса is_staff"})


        return func(request, *args, **kwargs)
    return wrapper
