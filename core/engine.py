# core/engine.py
# Base inference engine classes


class BaseInferenceEngine:
    """Abstract base class for all inference engines."""

    def load_model(self, model_path: str):
        raise NotImplementedError

    def infer(self, inputs):
        raise NotImplementedError

    def shutdown(self):
        raise NotImplementedError
