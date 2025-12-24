"""
CORE VENDOR MODELS - SAP LFA1/LFB1/LFM1 + Oracle AP_SUPPLIERS
Encryption: KMS Envelope 
"""
from django.db import models
from django.utils import timezone
import uuid
from django.core.validators import RegexValidator
 
class TimeStampedModel(models.Model):
    """Audit Trail Base (Immutable)"""
    id = models.UUIDField(primary_key=True, default=uuid.uuid4, editable=False)
    created_at = models.DateTimeField(default=timezone.now)
    updated_at = models.DateTimeField(auto_now=True)
    created_by = models.CharField(max_length=100)  # Agent/User
    is_active = models.BooleanField(default=True)
    
    class Meta:
        abstract = True
 
class OnboardingRequest(TimeStampedModel):
    """
    PRIMARY ENTRY POINT (Source 32,44)
    Triggers: Portal/SAP/Oracle/API/Batch
    """
    SOURCE_SYSTEMS = [
        ('PORTAL', 'Vendor Portal'),
        ('SAP', 'SAP ERP'),
        ('ORACLE', 'Oracle EBS'),
        ('ISR', 'ISR System'),
        ('API', 'External API'),
        ('BATCH', 'Batch Processing'),
    ]
    
    REQUEST_TYPES = [
        ('NEW_VENDOR', 'New Vendor'),
        ('UPDATE_VENDOR', 'Update Vendor'),
        ('NEW_SITE', 'New Vendor Site'),
        ('RENEWAL', 'Document Renewal'),
    ]
    
    STATUS_CHOICES = [
        ('RECEIVED', 'Received'),
        ('PROCESSING', 'AI Processing'),
        ('VALIDATED', 'Validated'),
        ('APPROVED', 'Approved'),
        ('ERP_SYNCED', 'ERP Synced'),
        ('FAILED', 'Failed'),
        ('DUPLICATE', 'Duplicate Found'),
    ]
    
    request_id = models.CharField(max_length=50, unique=True)
    source_system = models.CharField(max_length=20, choices=SOURCE_SYSTEMS)
    request_type = models.CharField(max_length=30, choices=REQUEST_TYPES)
    status = models.CharField(max_length=20, choices=STATUS_CHOICES, default='RECEIVED')
    workflow_instance_id = models.CharField(max_length=50, null=True, blank=True)  # LangGraph
    vendor_ref = models.CharField(max_length=50, null=True, blank=True)
    
    class Meta:
        db_table = 'onboarding_requests'
        indexes = [
            models.Index(fields=['request_id', 'status']),
            models.Index(fields=['source_system', 'created_at']),
        ]
 
class VendorMaster(TimeStampedModel):
    """
    CORE VENDOR MASTER (Sources 6,25,35)
    SAP: LFA1/LFB1/LFM1 | Oracle: AP_SUPPLIERS
    """
    # SAP Keys (Mandatory)
    sap_vendor_code = models.CharField(max_length=10, unique=True, null=True, blank=True)
    sap_company_code = models.CharField(max_length=4)           # 1000,2000
    sap_purchase_org = models.CharField(max_length=4)           # WTCH,PEW,MPED,MBA
    sap_account_group = models.CharField(max_length=4)          # RGDV,SERV,RGOV
    
    # Oracle Keys
    oracle_vendor_id = models.CharField(max_length=15, null=True, blank=True)
    oracle_site_id = models.CharField(max_length=15, null=True, blank=True)
    
    # PII - ENCRYPTED FIELDS (Your Responsibility #11-13 ⭐)
    pan_number_encrypted = models.BinaryField(null=True, blank=True)  # KMS Envelope
    pan_number_hash = models.CharField(max_length=64, unique=True, null=True, blank=True)  # SHA256
    gstin_number_encrypted = models.BinaryField(null=True, blank=True)
    bank_account_encrypted = models.BinaryField(null=True, blank=True)
    
    # Primary Details (Source 6,25)
    vendor_name = models.CharField(max_length=240)              # SAP LFA1.NAME1
    first_name = models.CharField(max_length=50, null=True)
    last_name = models.CharField(max_length=60, null=True)
    business_legal_name = models.CharField(max_length=240)
    
    # Statutory (Source 18)
    is_msme_registered = models.BooleanField(default=False)
    msme_number = models.CharField(max_length=20, null=True, blank=True)
    
    # Financial
    payment_terms = models.CharField(max_length=10, null=True)
    currency = models.CharField(max_length=3, default='INR')
    
    # Status
    onboarding_status = models.CharField(
        max_length=20,
        choices=[
            ('DRAFT', 'Draft'),
            ('SUBMITTED', 'Submitted'),
            ('APPROVED', 'Approved'),
            ('ONBOARDED', 'Onboarded'),
            ('REJECTED', 'Rejected'),
        ],
        default='DRAFT'
    )
    
    class Meta:
        db_table = 'vendors'
        indexes = [
            models.Index(fields=['pan_number_hash']),
            models.Index(fields=['sap_vendor_code']),
            models.Index(fields=['sap_company_code', 'sap_purchase_org']),
        ]
 
class VendorDocument(TimeStampedModel):
    """
    STATUTORY DOCUMENTS (Source 18,40)
    PAN/GST/MSME/Cancelled Cheque - S3 + KMS
    """
    DOC_TYPES = [
        ('PAN', 'PAN Card'),
        ('GSTIN', 'GST Certificate'),
        ('MSME', 'MSME/Udyam Certificate'),
        ('CHEQUE', 'Cancelled Cheque'),
        ('CIN', 'Company Incorporation'),
    ]
    
    vendor = models.ForeignKey(VendorMaster, on_delete=models.CASCADE, related_name='documents')
    doc_type = models.CharField(max_length=20, choices=DOC_TYPES)
    s3_key = models.CharField(max_length=500)                      # Encrypted S3 Path
    kms_encryption_key_id = models.CharField(max_length=200)       # KMS Key ARN
    confidence_score = models.FloatField(null=True, blank=True)    # Textract Score
    is_verified = models.BooleanField(default=False)
    document_version = models.PositiveIntegerField(default=1)
    
    class Meta:
        db_table = 'vendor_documents'
        unique_together = ['vendor', 'doc_type', 'document_version']
 
 
 
