from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status


class IntegrationSampleView(APIView):
	"""Sample endpoints for the `integration` app.

	GET /api/v1/integration/sample/ -> basic metadata
	"""
	permission_classes = [AllowAny]

	def get(self, request, *args, **kwargs):
		data = {
			"message": "Integration - Sample API",
			"status": "ok",
			"capabilities": ["sap", "oracle", "mapping"],
			"version": "1.0",
		}
		return Response(data)


class IntegrationEchoView(APIView):
	"""Echo endpoint for integration demos.

	POST /api/v1/integration/echo/ -> returns posted JSON
	"""
	permission_classes = [AllowAny]

	def post(self, request, *args, **kwargs):
		return Response({"received": request.data}, status=status.HTTP_200_OK)
