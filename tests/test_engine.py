# tests/test_engine.py
# Unit tests for the base inference engine

import pytest
from core.engine import BaseInferenceEngine


class ConcreteEngine(BaseInferenceEngine):
    def load_model(self, model_path: str):
        self.model_path = model_path

    def infer(self, inputs):
        return {"output": inputs}

    def shutdown(self):
        pass


def test_load_model():
    engine = ConcreteEngine()
    engine.load_model("/tmp/fake_model")
    assert engine.model_path == "/tmp/fake_model"


def test_infer_returns_output():
    engine = ConcreteEngine()
    result = engine.infer({"text": "hello"})
    assert "output" in result


def test_abstract_methods_raise():
    engine = BaseInferenceEngine()
    with pytest.raises(NotImplementedError):
        engine.load_model("")
    with pytest.raises(NotImplementedError):
        engine.infer(None)
    with pytest.raises(NotImplementedError):
        engine.shutdown()
