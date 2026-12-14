from app.ai.base_provider import BaseAIProvider


class APIProvider(BaseAIProvider):
    """
    API-based AI provider.
    """

    def __init__(self, api_key: str, model_name: str):
        self.api_key = api_key
        self.model_name = model_name

    def generate_response(self, prompt: str) -> str:
        """
        Generate a response using an external AI API.
        """
        raise NotImplementedError(
            "API communication will be implemented in the next stage."
        )
