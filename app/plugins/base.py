from abc import ABC, abstractmethod
from app.models.content import GeneratedContent

class BasePlugin(ABC):
    @property
    @abstractmethod
    def platform_name(self) -> str:
        pass

    @abstractmethod
    async def post(self, content: GeneratedContent) -> dict:
        """
        Post the generated content to the specific social media platform.
        Returns a dictionary with status and platform-specific post ID.
        """
        pass
