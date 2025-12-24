from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status


class AuditSampleView(APIView):
	"""Sample endpoints for the `audit` app.

	GET /api/v1/audit/sample/ -> basic metadata
	"""
	permission_classes = [AllowAny]

	def get(self, request, *args, **kwargs):
		data = {
			"message": "Audit - Sample API",
			"status": "ok",
			"capabilities": ["logging", "immutable_audit", "trail"],
			"version": "1.0",
		}
		return Response(data)


class AuditEchoView(APIView):
	"""Echo endpoint for audit demos.

	POST /api/v1/audit/echo/ -> returns posted JSON
	"""
	permission_classes = [AllowAny]

	def post(self, request, *args, **kwargs):
		return Response({"received": request.data}, status=status.HTTP_200_OK)
