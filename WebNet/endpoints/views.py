from django.shortcuts import render
from django.http import HttpResponse
from .models import Endpoint
from django.shortcuts import get_object_or_404

def endpoint_view(request, uuid):
    endpoint = get_object_or_404(Endpoint, endpoint_id=uuid)
    return render(request, 'endpoints/request.html', {'endpoint':endpoint})   



    

# Create your views here.
