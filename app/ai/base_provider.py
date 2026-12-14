from abc import ABC, abstractmethod


class BaseAIProvider(ABC):
    """
    Common interface for all AI providers.
    """

    @abstractmethod
    def generate_response(self, prompt: str) -> str:
        """
        Generate a response using the selected AI provider.

        Args:
            prompt: The input prompt containing the CTF challenge.

        Returns:
            The AI-generated response.
        """
        pass

