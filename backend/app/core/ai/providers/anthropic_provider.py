from typing import Any, Dict, Optional, Type, TypeVar
from pydantic import BaseModel
from backend.app.core.ai.providers.base import BaseAIProvider
from backend.app.core.config import settings
from backend.app.core.logging import get_logger

logger = get_logger(__name__)
T = TypeVar("T", bound=BaseModel)

class AnthropicProvider(BaseAIProvider):
    """
    Anthropic Claude-specific service integration.
    """

    def __init__(self) -> None:
        self.api_key = settings.ANTHROPIC_API_KEY
        if not self.api_key:
            logger.warning("Anthropic API key is missing. AnthropicProvider will operate in local development sandbox mode.")

    async def generate_text(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> str:
        logger.info(f"AnthropicProvider generate_text called. Claude temperature: {temperature or 'default'}")
        return f"[Mock Anthropic response] Claude parsed prompt: '{prompt[:40]}...'"

    async def analyze_image(
        self,
        image_bytes: bytes,
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> str:
        logger.info("AnthropicProvider analyze_image vision analysis invoked.")
        return "[Mock Anthropic vision analysis] Claude scanned image details."

    async def generate_structured_output(
        self,
        prompt: str,
        response_model: Type[T],
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> T:
        logger.info(f"AnthropicProvider generate_structured_output called targeting model: {response_model.__name__}")

        # Similar mock schema validation
        dummy_data = {}
        if issubclass(response_model, BaseModel):
            for name, field in response_model.model_fields.items():
                if field.annotation is str:
                    dummy_data[name] = f"Claude Mock {name}"
                elif field.annotation is float:
                    dummy_data[name] = 0.90
                elif field.annotation is int:
                    dummy_data[name] = 1
                elif field.annotation is dict or getattr(field.annotation, "__origin__", None) is dict:
                    dummy_data[name] = {"claude_field": "claude_value"}
                else:
                    dummy_data[name] = None

        return response_model.model_validate(dummy_data)
