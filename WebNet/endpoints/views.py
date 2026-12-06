from django.shortcuts import render
from django.http import HttpResponse
from .models import Endpoint
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from events.models import Event
import json

@csrf_exempt
def endpoint_view(request, uuid):
    endpoint = get_object_or_404(Endpoint, endpoint_id=uuid)

    if request.method == "POST":
        data = json.loads(request.body)
        event = Event.objects.create(
            endpoint=endpoint,
            request_type=request.method,
            data=data
        )
        return JsonResponse({
            "message": "Webhook received!",
            "method": request.method
        })
    event = Event.objects.create(
            endpoint=endpoint,
            request_type=request.method,
        )
    return JsonResponse({
        "message": "Endpoint is active"
    })


    

# Create your views here.
