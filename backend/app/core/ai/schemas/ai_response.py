from typing import Any, Dict, Optional
from pydantic import BaseModel, Field

class AIResponse(BaseModel):
    """
    Standardized, strictly-validated JSON response schema returned by the AI Gateway
    and all future specialized multi-agent subtasks.
    """
    status: str = Field(
        ...,
        description="The status of the task execution (e.g. 'success', 'warning', 'failed')."
    )
    message: str = Field(
        ...,
        description="A clear human-readable explanation of the AI output or agent status."
    )
    data: Dict[str, Any] = Field(
        default_factory=dict,
        description="Arbitrary structured data dictionary containing agent-specific parsed attributes."
    )
    confidence: float = Field(
        default=1.0,
        ge=0.0,
        le=1.0,
        description="The confidence score of the model generation between 0.0 and 1.0."
    )
