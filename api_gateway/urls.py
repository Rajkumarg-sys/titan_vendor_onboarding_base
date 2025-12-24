from django.urls import path
from .views import SampleView, EchoView

app_name = 'api_gateway'

urlpatterns = [
    # Demo endpoints for client/manager review
    path('sample/', SampleView.as_view(), name='sample'),
    path('echo/', EchoView.as_view(), name='echo'),
]
