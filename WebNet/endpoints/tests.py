from django.test import TestCase, RequestFactory
from .models import Endpoint
from events.models import Event
from django.urls import reverse
from django.contrib.auth.models import User
from . import views
import uuid


class EndpointTest(TestCase):
    def setUp(self):
        self.endpoint = Endpoint.objects.create()
        self.url = reverse(
            "endpoint_view",
            kwargs={"uuid":self.endpoint.endpoint_id}
        )

    def test_post_request_creates_events(self):
        response = self.client.post(
            self.url,
            data={"event":"user.created"},
            content_type="application/json"
        )

        self.assertEqual(response.status_code, 200)
        self.assertEqual(Event.objects.count(), 1)

        event = Event.objects.first()

        self.assertEqual(event.request_type, "POST")
        self.assertEqual(event.data["event"], "user.created")

class EndpointViewTest(TestCase):
    def setUp(self):
        self.factory = RequestFactory()
        self.user = User.objects.create_user(
            username="yash", email="yash@gmail.com", password="secret"
        )
        
        self.endpoint = Endpoint.objects.create(
            name="dummy_name", user=self.user
        )


    def test_details(self):
        request = self.factory.get("/")
        request.user = self.user
        response = views.endpoint_view(request, self.endpoint.endpoint_id)

        self.assertEqual(response.status_code, 200)
        

# Create your tests here.
