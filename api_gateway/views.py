from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status


class SampleView(APIView):
	"""Simple sample endpoint for demos.

	GET /api/v1/gateway/sample/ -> returns basic JSON metadata
	"""
	permission_classes = [AllowAny]

	def get(self, request, *args, **kwargs):
		data = {
			"message": "Titan Vendor Onboarding - Sample API",
			"status": "ok",
			"features": ["sample", "echo"],
			"version": "1.0",
		}
		return Response(data)


class EchoView(APIView):
	"""Echo endpoint to demonstrate POST behavior.

	POST /api/v1/gateway/echo/ -> returns the JSON that was posted
	"""
	permission_classes = [AllowAny]

	def post(self, request, *args, **kwargs):
		# simply echo back received payload for demo/testing
		return Response({"received": request.data}, status=status.HTTP_200_OK)

