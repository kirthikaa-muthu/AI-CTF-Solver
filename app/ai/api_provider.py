
from openai import OpenAI
from app.ai.base_provider import BaseAIProvider


class APIProvider(BaseAIProvider):
    """
    API-based AI provider using OpenAI.
    """

    def __init__(self, api_key: str, model_name: str):
        if not api_key:
            raise ValueError("OpenAI API key is required.")

        if not model_name:
            raise ValueError("Model name is required.")

        self.api_key = api_key
        self.model_name = model_name
        self.client = OpenAI(api_key=api_key)

    def generate_response(self, prompt: str) -> str:
        """
        Generate a response using the OpenAI Responses API.
        """

        response = self.client.responses.create(
            model=self.model_name,
            input=prompt
        )

        return response.output_text

