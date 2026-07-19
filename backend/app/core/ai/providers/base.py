from abc import ABC, abstractmethod
from typing import Any, Dict, Optional, Type, TypeVar
from pydantic import BaseModel
from backend.app.core.ai.schemas.ai_response import AIResponse

T = TypeVar("T", bound=BaseModel)

class BaseAIProvider(ABC):
    """
    Abstract Base Class for all AI model providers.
    All integrations (OpenAI, Anthropic, Google, Mock) must strictly adhere to this interface.
    """

    @abstractmethod
    async def generate_text(
        self,
        prompt: str,
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> str:
        """
        Asynchronously generates standard text response from prompt.
        """
        pass

    @abstractmethod
    async def analyze_image(
        self,
        image_bytes: bytes,
        prompt: str,
        system_prompt: Optional[str] = None
    ) -> str:
        """
        Asynchronously processes and extracts data from vision/images models.
        """
        pass

    @abstractmethod
    async def generate_structured_output(
        self,
        prompt: str,
        response_model: Type[T],
        system_prompt: Optional[str] = None,
        temperature: Optional[float] = None
    ) -> T:
        """
        Asynchronously parses outputs rigidly matching a target Pydantic schema model.
        """
        pass
