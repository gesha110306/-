from typing import Any, Dict, Optional, Type, TypeVar
from pydantic import BaseModel

from backend.app.core.ai.providers.base import BaseAIProvider
from backend.app.core.ai.providers.openai_provider import OpenAIProvider
from backend.app.core.ai.providers.anthropic_provider import AnthropicProvider
from backend.app.core.ai.schemas.ai_response import AIResponse
from backend.app.core.config import settings
from backend.app.core.logging import get_logger

logger = get_logger(__name__)
T = TypeVar("T", bound=BaseModel)

class AIGateway:
    """
    Core AI Gateway abstraction layer for HostPilot AI.
    Shields all business domains and specialized agents from direct SDK dependencies (OpenAI, Anthropic, Google).
    Loads the dynamically configured provider at runtime and handles structured fallback schemes.
    """

    def __init__(self, provider_override: Optional[str] = None) -> None:
        # Load provider from override or global system settings
        self.provider_name = (provider_override or settings.AI_PROVIDER).lower()
        self.provider: BaseAIProvider = self._resolve_provider()
        logger.info(f"AIGateway initialized successfully. Active Provider: {self.provider_name}")

    def _resolve_provider(self) -> BaseAIProvider:
        """
        Dynamically instantiates and returns the configured provider instance.
        """
        if self.provider_name == "openai":
            return OpenAIProvider()
        elif self.provider_name == "anthropic":
            return AnthropicProvider()
        else:
            # Fallback to OpenAI as the primary default
            logger.warning(f"Unknown or unsupported provider '{self.provider_name}'. Falling back to OpenAIProvider.")
            return OpenAIProvider()

    async def generate_text(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> str:
        """
        Routes the text generation request to the active LLM provider.
        """
        try:
            return await self.provider.generate_text(
                prompt=prompt,
                system_prompt=system_prompt,
                temperature=temperature
            )
        except Exception as e:
            logger.error(f"Error in AIGateway generate_text under provider '{self.provider_name}': {str(e)}")
            raise

    async def analyze_image(
        self,
        image_bytes: bytes,
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> str:
        """
        Routes vision analysis tasks to the active LLM provider.
        """
        try:
            return await self.provider.analyze_image(
                image_bytes=image_bytes,
                prompt=prompt,
                system_prompt=system_prompt
            )
        except Exception as e:
            logger.error(f"Error in AIGateway analyze_image under provider '{self.provider_name}': {str(e)}")
            raise

    async def generate_structured_output(
        self,
        prompt: str,
        response_model: Type[T],
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> T:
        """
        Routes structured data generation, ensuring outputs always validate against a rigid Pydantic model.
        """
        try:
            return await self.provider.generate_structured_output(
                prompt=prompt,
                response_model=response_model,
                system_prompt=system_prompt,
                temperature=temperature
            )
        except Exception as e:
            logger.error(f"Error in AIGateway generate_structured_output under provider '{self.provider_name}': {str(e)}")
            raise
