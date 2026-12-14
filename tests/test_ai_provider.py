import pytest

from app.ai.base_provider import BaseAIProvider
from app.ai.api_provider import APIProvider


def test_api_provider_inherits_base_provider():
    provider = APIProvider("test-key", "test-model")

    assert isinstance(provider, BaseAIProvider)


def test_api_provider_initialization():
    provider = APIProvider("test-key", "test-model")

    assert provider.api_key == "test-key"
    assert provider.model_name == "test-model"


def test_api_provider_not_implemented():
    provider = APIProvider("test-key", "test-model")

    with pytest.raises(NotImplementedError):
        provider.generate_response("Test CTF challenge")

