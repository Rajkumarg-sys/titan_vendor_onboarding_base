from django.urls import path
from .views import CoreSampleView, CoreEchoView

app_name = 'core'

urlpatterns = [
    path('sample/', CoreSampleView.as_view(), name='sample'),
    path('echo/', CoreEchoView.as_view(), name='echo'),
]
