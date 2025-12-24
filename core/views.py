from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status


class CoreSampleView(APIView):
	"""Sample endpoints for the `core` app.

	GET /api/v1/core/sample/ -> basic metadata
	"""
	permission_classes = [AllowAny]

	def get(self, request, *args, **kwargs):
		data = {
			"message": "Core - Sample API",
			"status": "ok",
			"capabilities": ["encryption", "kms", "secrets"],
			"version": "1.0",
		}
		return Response(data)


class CoreEchoView(APIView):
	"""Echo endpoint for core demos.

	POST /api/v1/core/echo/ -> returns posted JSON
	"""
	permission_classes = [AllowAny]

	def post(self, request, *args, **kwargs):
		return Response({"received": request.data}, status=status.HTTP_200_OK)
