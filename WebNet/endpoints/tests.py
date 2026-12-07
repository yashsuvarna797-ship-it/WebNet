from django.test import TestCase
from .models import Endpoint
from events.models import Event
from django.urls import reverse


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
        

# Create your tests here.
