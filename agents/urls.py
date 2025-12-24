from django.urls import path
from .views import AgentsSampleView, AgentsEchoView

app_name = 'agents'

urlpatterns = [
    path('sample/', AgentsSampleView.as_view(), name='sample'),
    path('echo/', AgentsEchoView.as_view(), name='echo'),
]
