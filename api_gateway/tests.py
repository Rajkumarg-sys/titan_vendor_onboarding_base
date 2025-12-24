from django.test import TestCase
from rest_framework.test import APIClient


class SampleAPITest(TestCase):
    def setUp(self):
        self.client = APIClient()

    def test_sample_get(self):
        """GET the sample endpoint and assert basic structure"""
        resp = self.client.get('/api/v1/gateway/sample/')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn('message', data)
        self.assertEqual(data.get('status'), 'ok')

    def test_echo_post(self):
        """POST to echo endpoint and assert payload is returned"""
        payload = {"company": "Acme", "id": 123}
        resp = self.client.post('/api/v1/gateway/echo/', payload, format='json')
        self.assertEqual(resp.status_code, 200)
        data = resp.json()
        self.assertIn('received', data)
        self.assertEqual(data['received'], payload)


from rest_framework.test import APIClient


