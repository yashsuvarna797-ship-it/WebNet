from django.shortcuts import render
from django.http import HttpResponse
from .models import Endpoint

def create_url_view(request):
    uuid = Endpoint.objects.create()
    return HttpResponse(f"https://webnet.com/{uuid.endpoint_id}")

def validate_url_view(request, endpoint_id):
    endpoint = Endpoint.objects.filter(endpoint_id=endpoint_id)
    if endpoint:
        return HttpResponse("Exists")
    return HttpResponse("Doesn't Exists")


    

# Create your views here.
