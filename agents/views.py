from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework.permissions import AllowAny
from rest_framework import status


class AgentsSampleView(APIView):
	"""Sample endpoints for the `agents` app.

	GET /api/v1/agents/sample/ -> basic metadata
	"""
	permission_classes = [AllowAny]

	def get(self, request, *args, **kwargs):
		data = {
			"message": "Agents - Sample API",
			"status": "ok",
			"capabilities": ["workflow", "orchestration", "ai"],
			"version": "1.0",
		}
		return Response(data)


class AgentsEchoView(APIView):
	"""Echo endpoint for agents demos.

	POST /api/v1/agents/echo/ -> returns posted JSON
	"""
	permission_classes = [AllowAny]

	def post(self, request, *args, **kwargs):
		return Response({"received": request.data}, status=status.HTTP_200_OK)
