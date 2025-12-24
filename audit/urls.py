from django.urls import path
from .views import AuditSampleView, AuditEchoView

app_name = 'audit'

urlpatterns = [
    path('sample/', AuditSampleView.as_view(), name='sample'),
    path('echo/', AuditEchoView.as_view(), name='echo'),
]
