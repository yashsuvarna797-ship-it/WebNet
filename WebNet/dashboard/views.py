from django.shortcuts import render, redirect
import endpoints.models as endpoints_models

def index_view(request):
    endpoint_url = request.session.get("endpoint_url")
    
    if endpoint_url:
        return render(request, "dashboard/index.html", {"endpoint_url":endpoint_url})
    
    endpoint = endpoints_models.Endpoint.objects.create()
    endpoint_url = f"https://127.0.0.1:8000/{endpoint.endpoint_id}/"
    request.session["endpoint_url"] = endpoint_url
    return render(request, "dashboard/index.html", {"endpoint_url":endpoint_url})



# Create your views here.
