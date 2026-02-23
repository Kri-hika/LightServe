# core/quantizer.py
# INT8 / INT4 quantization (Week 2)


class Quantizer:
    """Handles post-training quantization of model weights and activations."""

    def quantize_int8(self, tensor):
        raise NotImplementedError

    def quantize_int4(self, tensor):
        raise NotImplementedError

    def dequantize(self, tensor, scale, zero_point):
        raise NotImplementedError
