from django.shortcuts import render
from django.http import HttpResponse
from .models import Endpoint
from django.shortcuts import get_object_or_404
from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse
from events.models import Event
import json
from . import utility
from django.views.generic.detail import DetailView

@csrf_exempt
def endpoint_view(request, uuid):
    endpoint = get_object_or_404(Endpoint, endpoint_id=uuid)

    data = {}

    header = dict(request.headers)
    query_params = request.GET.dict()   
    ip_address = request.META.get("REMOTE_ADDR")  
    country = utility.get_country(ip_address)

    
    if request.method in ["POST", "PUT", "PATCH"]:
        if request.content_type == "application/json":
            try:
                data = json.loads(request.body)
            except json.JSONDecodeError:
                data = {"error":"Invalid JSON"}
        else:
            data = request.body.decode("utf-8", errors="replace")

    
    event = Event.objects.create(
        endpoint=endpoint,
        request_type=request.method,
        data=data,
        headers=header,
        query_params=query_params,
        ip_address=ip_address,
        country=country
    )
    all_events = Event.objects.filter(endpoint=endpoint).order_by("-received_at")
    recent_event = all_events.first()

    if request.method in ["POST", "PUT", "PATCH"]:
        return JsonResponse({"message":"Webhook received"}, status=200)
    
    return render(request, 'endpoints/request.html',
                  {'recent_event':recent_event,
                'all_events':all_events})


class EventDetailView(DetailView):
    model = Event
    template_name = "endpoints/request_detail.html"


