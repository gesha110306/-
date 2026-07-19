import pytest
from pydantic import BaseModel, Field
from backend.app.core.ai.gateway import AIGateway
from backend.app.core.ai.schemas.ai_response import AIResponse

class MockPropertyModel(BaseModel):
    name: str = Field(..., description="Property name")
    score: float = Field(..., description="Confidence ranking score")

@pytest.mark.anyio
async def test_ai_gateway_text_generation() -> None:
    # 1. Initialize gateway with default OpenAI provider
    gateway = AIGateway(provider_override="openai")
    assert gateway.provider_name == "openai"

    response = await gateway.generate_text("Analyze listing data")
    assert "[Mock OpenAI response]" in response

@pytest.mark.anyio
async def test_ai_gateway_vision() -> None:
    gateway = AIGateway(provider_override="anthropic")
    assert gateway.provider_name == "anthropic"

    response = await gateway.analyze_image(b"dummy_bytes", "Extract address")
    assert "[Mock Anthropic vision analysis]" in response

@pytest.mark.anyio
async def test_ai_gateway_structured_output() -> None:
    gateway = AIGateway(provider_override="openai")

    # Generate validated output matching our Pydantic target MockPropertyModel
    result = await gateway.generate_structured_output(
        prompt="Generate standard property metadata context",
        response_model=MockPropertyModel
    )

    assert isinstance(result, MockPropertyModel)
    assert result.name == "Mock name"
    assert result.score == 0.95
