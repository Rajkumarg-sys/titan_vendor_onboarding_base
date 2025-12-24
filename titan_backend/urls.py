"""
URL configuration for titan_backend project.

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
''' 

TITAN VENDOR ONBOARDING API GATEWAY
Swagger: http://127.0.0.1:8000/api/docs/
Redoc: http://127.0.0.1:8000/api/redoc/

'''


from django.contrib import admin
from django.urls import path, include
from rest_framework import permissions
from drf_yasg.views import get_schema_view
from drf_yasg import openapi
 
schema_view = get_schema_view(
    openapi.Info(
        title="Titan Vendor Onboarding API v1.0",
        default_version='v1.0',
        description="""
        **ENTERPRISE AGENTIC AI PLATFORM**
        - SAP Vendor Master Creation 
        - Oracle AP_SUPPLIERS Integration
        - KMS Encryption (PAN/GST/Bank)
        - Multi-Agent Workflows (LangGraph)
        - Immutable Audit Trail
        
        """,
        contact = openapi.Contact(email="backend@titansystem.com"),
        license=openapi.License(name="Enterprise Internal"),
    ),
    public=True,
    permission_classes=[permissions.AllowAny],
)
 
urlpatterns = [
    # Documentation 
    path('admin/', admin.site.urls),
    path('api/docs/', schema_view.with_ui('swagger', cache_timeout=0), name='api_docs'),
    path('api/redoc/', schema_view.with_ui('redoc', cache_timeout=0), name='redoc'),
    
    # Endpoints
    path('api/v1/integration/', include('integration.urls')),
    path('api/v1/agents/', include('agents.urls')),
    path('api/v1/core/', include('core.urls')),
    path('api/v1/audit/', include('audit.urls')),
    path('api/v1/gateway/', include('api_gateway.urls')),
]

