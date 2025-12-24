"""
IMMUTABLE AUDIT TRAIL 
SAP/Oracle + Agent Interactions
"""
from core.models.vendor import TimeStampedModel


class AgentExecutionLog(TimeStampedModel):
    """
    AGENT EXECUTION AUDIT (Immutable)
    """
    request_id = models.UUIDField()
    agent_name = models.CharField(max_length=50)  # ExtractionAgent, ApprovalAgent
    operation = models.CharField(max_length=50)   # LLM_CALL, TOOL_CALL, ERP_SYNC
    input_tokens = models.PositiveIntegerField(default=0)
    output_tokens = models.PositiveIntegerField(default=0)
    latency_ms = models.PositiveIntegerField()
    cost_usd = models.DecimalField(max_digits=10, decimal_places=6, default=0)
    input_summary = models.TextField()            # PII-safe
    output_summary = models.TextField()
    errors = models.JSONField(null=True, blank=True)
    workflow_instance_id = models.CharField(max_length=50)
    
    class Meta:
        db_table = 'agent_execution_log'
        ordering = ['-created_at']
