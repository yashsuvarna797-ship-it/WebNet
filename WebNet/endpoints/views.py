from django.shortcuts import render
from django.http import HttpResponse
from .models import Endpoint
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse

@csrf_exempt
def endpoint_view(request, uuid):
    endpoint = get_object_or_404(Endpoint, endpoint_id=uuid)

    if request.method == "POST":
        return JsonResponse({
            "message": "Webhook received!",
            "method": request.method
        })

    return JsonResponse({
        "message": "Endpoint is active"
    })


    

# Create your views here.
