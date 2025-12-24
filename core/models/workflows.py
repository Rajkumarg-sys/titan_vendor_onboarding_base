"""
WORKFLOW MODELS 
5-Stage Approval: Sourcing → Finance → Tax → Lead → Final
"""
from core.models.vendor import TimeStampedModel


class WorkflowState(TimeStampedModel):
    """
    MAIN WORKFLOW ORCHESTRATION (LangGraph Integration)
    """
    WORKFLOW_STAGES = [
        ('STAGE_0_INITIATED', 'Initiated - Sourcing'),
        ('STAGE_1_SOURCING_APPROVAL', 'Sourcing Approval'),
        ('STAGE_2_FINANCE_VALIDATION', 'Finance Validation'),
        ('STAGE_3_TAX_COMPLIANCE', 'Tax Compliance'),
        ('STAGE_4_LEAD_APPROVAL', 'Lead Approval'),
        ('STAGE_5_ERP_SYNC', 'ERP Synchronization'),
        ('STAGE_6_COMPLETED', 'Onboarded'),
    ]
    
    vendor = models.ForeignKey(VendorMaster, on_delete=models.CASCADE)
    current_stage = models.CharField(max_length=30, choices=WORKFLOW_STAGES, default='STAGE_0_INITIATED')
    status = models.CharField(max_length=20, default='PENDING', choices=[
        ('PENDING', 'Pending'),
        ('IN_PROGRESS', 'In Progress'),
        ('APPROVED', 'Approved'),
        ('REJECTED', 'Rejected'),
        ('ESCALATED', 'Escalated'),
    ])
    workflow_instance_id = models.CharField(max_length=50)  # LangGraph ID
    next_agent = models.CharField(max_length=50, null=True)  # Next Agent Name
    
    class Meta:
        db_table = 'workflow_states'
        unique_together = ['vendor', 'workflow_instance_id']
 
class ApprovalStep(TimeStampedModel):
    """
    INDIVIDUAL APPROVAL STEPS (Parallel Approvals)
    """
    workflow = models.ForeignKey(WorkflowState, on_delete=models.CASCADE)
    stage_number = models.PositiveIntegerField()  # 1-6
    approver_role = models.CharField(max_length=50)  # SourcingLead, Finance, Tax
    status = models.CharField(max_length=20, default='PENDING')
    comments = models.TextField(null=True, blank=True)
    
    class Meta:
        db_table = 'approval_steps'
 
