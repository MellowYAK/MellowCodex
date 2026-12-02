import pytest
from pydantic import ValidationError
from hub.model_settings import ModelSettings, field_metadata

def test_16000_output_and_context():
    settings = ModelSettings(context_tokens=16000, response_tokens=16000)
    assert settings.context_tokens == 16000
    assert settings.response_tokens == 16000
    assert 'maximum' not in field_metadata()['response_tokens']
    assert ModelSettings(response_tokens=16001).response_tokens == 16001
