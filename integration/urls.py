from django.urls import path
from .views import IntegrationSampleView, IntegrationEchoView

app_name = 'integration'

urlpatterns = [
    path('sample/', IntegrationSampleView.as_view(), name='sample'),
    path('echo/', IntegrationEchoView.as_view(), name='echo'),
]
